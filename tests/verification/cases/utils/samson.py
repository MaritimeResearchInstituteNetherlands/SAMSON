import geopandas as gpd
import numpy as np
import pandas as pd
import shapely
from scipy.stats import norm

# Constants
G = 9.813  # Magitude of the gravitational acceleration
RHO_AIR = 1.23  # Air density
RHO_WATER = 1025  # Sea water density

CD_WIND = 0.9  # Lateral wind resistance coefficient (ship)
CD_WATER = 0.8  # Lateral resistance coefficient (underwater body)

ENVIRONMENT = {"wind_waves": [{"beaufort": 0, "T_p": 0.001, "v_b": 0.001, "z_b": 0.000, "anchor_failure": 0.010},
                              {"beaufort": 1, "T_p": 0.780, "v_b": 1.030, "z_b": 0.100, "anchor_failure": 0.010},
                              {"beaufort": 2, "T_p": 1.870, "v_b": 2.570, "z_b": 0.300, "anchor_failure": 0.010},
                              {"beaufort": 3, "T_p": 3.060, "v_b": 4.370, "z_b": 0.500, "anchor_failure": 0.010},
                              {"beaufort": 4, "T_p": 4.620, "v_b": 6.940, "z_b": 1.000, "anchor_failure": 0.035},
                              {"beaufort": 5, "T_p": 6.210, "v_b": 9.770, "z_b": 1.500, "anchor_failure": 0.070},
                              {"beaufort": 6, "T_p": 7.700, "v_b": 12.590, "z_b": 2.000, "anchor_failure": 0.126},
                              {"beaufort": 7, "T_p": 9.240, "v_b": 15.680, "z_b": 2.500, "anchor_failure": 0.210},
                              {"beaufort": 8, "T_p": 10.810, "v_b": 19.020, "z_b": 3.000, "anchor_failure": 0.350},
                              {"beaufort": 9, "T_p": 12.440, "v_b": 22.620, "z_b": 3.500, "anchor_failure": 0.490},
                              {"beaufort": 10, "T_p": 14.090, "v_b": 26.470, "z_b": 4.000, "anchor_failure": 0.630},
                              {"beaufort": 11, "T_p": 15.790, "v_b": 30.580, "z_b": 4.500, "anchor_failure": 0.700},
                              {"beaufort": 12, "T_p": float('NaN'), "v_b": float('NaN'), "z_b": float('NaN'),
                               "anchor_failure": 1.000}, ]}
anchor_succes_probability = [1 - x['anchor_failure'] for x in ENVIRONMENT['wind_waves']]
# Build dataframe
df = pd.DataFrame.from_dict(ENVIRONMENT["wind_waves"])

# Derived quantities
df["omega"] = 2 * np.pi / df["T_p"]
df["wave_number"] = 4 * np.pi ** 2 / (df["T_p"] ** 2 * G)


def drift_coefficient(k_t):
    """
    Calculate drift coefficients to facilitate the drift speed function.

    Parameters
    ----------
    k_t : np.ndarray
        Coefficient [-]
    Returns
    -------
    np.ndarray
        Wave drift coefficient [-]
    """
    a = -1.4736
    b = 2.4765
    c = -0.0315

    return a * k_t ** 3 + b * k_t ** 2 + c * k_t


def drift_speed(bft_scale, draft, height):
    """
    Calculate drift speed contribution due to wind.

    Parameters
    ----------
    bft_scale : int
        Beaufort number 
    draft : np.ndarray
        Ship's draft [m]
    height : np.ndarray
        Ship's height [m], where "height - draft" corresponds with the exposed windage height.

    Returns
    -------
    np.ndarray
        Wind and waves induced drift speed [m/s].
    """
    row = df.loc[df["beaufort"] == bft_scale].iloc[0]

    omega = row["omega"]
    v_b = row["v_b"]
    z_b = row["z_b"]

    rkt = omega ** 2 / G * draft
    r = np.where(rkt <= 1, drift_coefficient(rkt), 1)

    t1 = (RHO_AIR * (height - draft) * CD_WIND / (RHO_WATER * draft * CD_WATER) * v_b ** 2)
    t3 = z_b ** 2 * G * r ** 2 / (8 * draft * CD_WATER)

    speed = np.sqrt(t1 + t3)

    return speed


def engine_repair(time):
    """
    Calculate probability that a collision between a ship and a static object will take place.

    Parameters
    ----------
    time : np.ndarray
        Delta t [s] between leaving the traffic object as a drifting ship and hitting the static object.
    Returns
    -------
    np.ndarray
        Probability [-]
    """
    probability = np.clip(3600 / (1.5 * (time - 900) + 3600), 0, 1)

    return probability


def anchor(bft_scale):
    """
    Calculate probability that a ram collision cannot be avoided.

    Parameters
    ----------
    distance : np.ndarray
        Distance [m] between leaving the traffic object as a ramming ship and hitting the static object.
    ship_length: np.ndarray
        Ship's length [m]    
    Returns
    -------
    np.ndarray
        Probability [-]
    """
    row = df.loc[df["beaufort"] == bft_scale].iloc[0]

    probability = row["anchor_failure"]

    return probability


def avoidance(distance, length):
    """
    Calculate probability that a ram collision cannot be avoided.

    Parameters
    ----------
    distance : np.ndarray
        Distance [m] between leaving the traffic object as a ramming ship and hitting the static object.
    ship_length: np.ndarray
        Ship's length [m]    
    Returns
    -------
    np.ndarray
        Probability [-]
    """
    a = 0.1
    probability = np.exp(-a * distance / length)

    return probability


def azimuth(line):
    x1, y1 = line.coords[0]
    x2, y2 = line.coords[-1]

    angle = np.arctan2(y2 - y1, x2 - x1)
    return angle  # radians


def ram_probability(ship_link, ship_speed, ship_length, ram_factor, n_ships, platform_selection, n_angles=300,
                    n_points=200, minimum_passing_distance=None):
    """
    Compute ram exposure, event frequency, and collision frequency for ship–object interactions.

    The function samples starting points along a shipping link and propagates
    stochastic ram trajectories based on a normal distribution of heading deviations.
    It then evaluates which trajectories intersect with offshore objects.

    Parameters
    ----------
    ship_link : shapely.geometry.LineString
        Geometry representing the ship route.
    ship_speed : float
        Ship speed [m/s].
    ship_length: float
        Length of the ship [m]
    ram_factor : float
        Failure probability factor (probability of loss of control).
    n_ships : float
        Traffic intensity (ships per unit time).
    platform_selection : GeoDataFrame or similar
        Collection of object geometries to test against.
    n_angles : int, optional
        Number of sampled heading deviations (default: 300).
    n_points : int, optional
        Number of start points along the link (default: 200).

    Returns
    -------
    exposure : ndarray
        Exposure per object (expected encounters).
    events : ndarray
        Expected number of drifting/ramming events.
    collisions : ndarray
        Estimated collision frequency per object.

    Notes
    -----
    - Ram trajectories are generated over a 24-hour drift distance.
    - Heading deviations follow a normal distribution (σ ≈ 0.2529 rad).
    - Collision probability combines geometric intersection and avoidance.
    """
    link_direction = azimuth(ship_link)
    ram_distance = ship_speed * 24 * 3600

    # sample start points
    start_points = shapely.line_interpolate_point(ship_link, np.linspace(0, 1, n_points), normalized=True)
    start_coords = shapely.get_coordinates(start_points)

    # sample headings
    q = (np.arange(n_angles) + 0.5) / n_angles
    angles = norm.ppf(q, loc=0, scale=0.2529)[:, None] + link_direction

    # build trajectories
    vectors = ram_distance * np.stack([np.cos(angles), np.sin(angles)], axis=2)
    trajectories = shapely.linestrings(np.stack([start_coords + vectors * 0, start_coords + vectors], axis=2))

    objects = np.asarray(platform_selection.geometry.values)

    # intersections
    intersects = shapely.intersects(trajectories, objects.reshape(-1, 1, 1))

    # avoidance
    distances = shapely.distance(start_points, objects.reshape(-1, 1))
    if minimum_passing_distance:
        hit_prob = avoidance(np.clip(distances, minimum_passing_distance, 10 ** 10), ship_length)
    else:
        hit_prob = avoidance(distances, ship_length)

    # outputs
    exposure = intersects.mean(axis=(1, 2)) * n_ships * ship_link.length
    events = exposure * ram_factor
    collisions = ((intersects.mean(axis=1) * hit_prob).mean(axis=1) * ship_link.length * ram_factor * n_ships)

    return exposure, events, collisions


def get_allision_probability(n_passages, drift_factor, distance, drift_speed, bft_scale, effective_length,
                             anchor_measure=False):
    repair_probability = engine_repair(distance * drift_speed ** -1)
    anchor_failure_probabilty = 1 - anchor_measure * anchor_succes_probability[bft_scale]
    collision_frequency = n_passages * drift_factor * effective_length * repair_probability * anchor_failure_probabilty
    return np.where(distance > 0, collision_frequency, 0)


def speed_reduction(bft):
    return np.clip(-0.01171875 * (bft - 4) ** 2 + 1 + (bft < 5), 0, 1)


def normalised_balanced_angles(angle):
    twopi = 2.0 * np.pi
    invtwopi = 1.0 / twopi
    return angle - np.round(angle * invtwopi) * twopi


def get_relative_angle(dir1, dir2):
    calculate_angle = (dir1 > -1) & (dir2 > -1)
    relative_angle = normalised_balanced_angles(dir2 - dir1).abs()
    return np.where(calculate_angle, relative_angle, np.nan)


def angle_difference(a, b):
    diff = np.mod((a - b + 180), 360) - 180
    return np.abs(diff)


def get_relative_velocity(u1, u2, angle):
    return np.sqrt(u1 ** 2 + u2 ** 2 - 2 * u1 * u2 * np.cos(angle))


def get_collision_width(u1, u2, b1, b2, l1, l2, angle):
    angle = np.mod(angle, 2 * np.pi)
    sin_angle = np.abs(np.sin(angle))
    cos_angle = np.cos(angle)
    relative_velocity = get_relative_velocity(u1, u2, angle)

    l1_term = l1 * u2 * sin_angle / relative_velocity
    l2_term = l2 * u1 * sin_angle / relative_velocity

    b1_term = b1 * np.sqrt(1 - (sin_angle * u2 / relative_velocity) ** 2)
    b2_term = b2 * np.sqrt(1 - (sin_angle * u1 / relative_velocity) ** 2)

    beam_total = b1_term + b2_term
    D_ij = l1_term + l2_term + beam_total

    D_i_to_j = l2_term + np.where(cos_angle > 0,
                                  np.where(u2 * cos_angle < u1, b1_term, 0) + np.where(u2 < u1 * cos_angle, b2_term, 0),
                                  beam_total / 2, )

    D_j_to_i = D_ij - D_i_to_j

    return D_ij, D_j_to_i / D_ij, D_i_to_j / D_ij


def calculate_exposures_cell(my_df):
    my_df = my_df.copy()

    my_df['u_ij'] = get_relative_velocity(my_df.speed_x, my_df.speed_y, my_df.theta)
    my_df['d_ij'], my_df['p_i'], my_df['p_j'] = get_collision_width(my_df.speed_x, my_df.speed_y, my_df.width_x,
                                                                    my_df.width_y, my_df.length_x, my_df.length_y,
                                                                    my_df.theta)

    my_df['exposures'] = (my_df.density_x * my_df.density_y * my_df.u_ij * my_df.d_ij * my_df.cell_area).fillna(0)
    my_df['events_i'] = (my_df['exposures'] * my_df['p_i'] * my_df.ship_ship_factor_x)
    my_df['events_j'] = (my_df['exposures'] * my_df['p_j'] * my_df.ship_ship_factor_y)

    return my_df


def headings(lines):
    xy0 = np.array([line.coords[0] for line in lines])
    xy1 = np.array([line.coords[-1] for line in lines])

    dx = xy1[:, 0] - xy0[:, 0]
    dy = xy1[:, 1] - xy0[:, 1]

    return (np.degrees(np.arctan2(dx, dy)) + 360) % 360


def get_link_traffic(case_path):
    links_gdf = gpd.read_file(f"{case_path}/export/links.shp")
    shiplinks = pd.read_csv(f'{case_path}/traffic/shiplinks.csv')
    shiplinkdata = pd.read_csv(f'{case_path}/modeldata/shiplinkdata.csv')
    shipcategories = pd.read_csv(f'{case_path}/traffic/shipcategories.csv')
    causationfactors = pd.read_csv(f"{case_path}/Causation/causationfactors.csv")
    links_gdf['direction'] = headings(links_gdf.geometry.to_crs(epsg=32631))
    link_traffic = shiplinks.rename(columns={'uid': 'trafficuid'}).merge(shiplinkdata, left_on='shiplinkdata_uid',
                                                                         right_on='uid').merge(shipcategories,
                                                                                               left_on='ship_uid',
                                                                                               right_on='uid').merge(
        causationfactors, on='ship_uid').merge(links_gdf, left_on='link_uid', right_on='uid')
    link_traffic['speed'] = link_traffic.speed.fillna(link_traffic.default_speed)

    use_cols = ['trafficuid', 'frequency', 'speed', 'length', 'width', 'direction', 'ship_ship_factor']
    link_traffic_a = link_traffic[use_cols]
    link_traffic_b = link_traffic[use_cols]
    link_traffic_a.columns = ['trafficA_uid', 'Q1', 'u1', 'l1', 'b1', 'dir1', 'ship_ship_factor_1']
    link_traffic_b.columns = ['trafficB_uid', 'Q2', 'u2', 'l2', 'b2', 'dir2', 'ship_ship_factor_2']

    return link_traffic, link_traffic_a, link_traffic_b


def get_cell_traffic(case_path):
    shipcells = pd.read_csv(f"{case_path}/traffic/shipcells.csv").rename(columns={'ship_category_uid': 'ship_uid'})
    shipcelldata = pd.read_csv(f"{case_path}/modeldata/shipcelldata.csv").rename(columns={"uid": 'celldata_uid'})
    causation_factors = pd.read_csv(f"{case_path}/causation/causationfactors.csv")
    shipcategories = pd.read_csv(f"{case_path}/traffic/shipcategories.csv").rename(columns={"uid": 'ship_uid'})

    cell_traffic = shipcells.merge(shipcelldata, on='celldata_uid').merge(causation_factors, on='ship_uid').merge(
        shipcategories, on='ship_uid')
    cell_traffic['speed'] = cell_traffic['speed'].fillna(cell_traffic['default_speed'])

    cell_traffic = cell_traffic.drop(
        columns=['default_speed', 'description', 'draft', 'height', 'type', 'drift_factor', 'ram_factor',
                 'celldata_uid'], errors='ignore')
    return cell_traffic


def get_uniform_theta_df(num_angular_bins=64):
    return pd.DataFrame(np.arange(num_angular_bins) * np.pi / num_angular_bins, columns=["theta"], ), num_angular_bins
