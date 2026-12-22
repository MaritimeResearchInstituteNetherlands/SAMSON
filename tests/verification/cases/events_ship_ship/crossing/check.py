import os
import sys
import tomllib


with open("main.toml", "rb") as f:
    metadata = tomllib.load(f)

path = metadata["externals"][0]

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), path)))

from utils.samson import *

# Workspace and file settings
ok = True
case_name = 'case1'
WORKSPACE = os.getcwd()
case_path = f"{WORKSPACE}/{case_name}"
linklink_exposures = pd.read_csv(f'{case_path}/results/linklink.csv')
links = pd.read_csv(f'{case_path}/area/links.csv')
links_gdf = gpd.read_file(f"{case_path}/export/links.shp")
waypoints = pd.read_csv(f'{case_path}/area/waypoints.csv')

linklink_exposures = linklink_exposures[np.rad2deg(linklink_exposures.angle) < 180]
links_gdf['direction'] = headings(links_gdf.geometry.to_crs(epsg=32631))

link_traffic, link_traffic_a, link_traffic_b = get_link_traffic(case_path)
linklink_merged = linklink_exposures.merge(link_traffic_a, on='trafficA_uid').merge(link_traffic_b, on='trafficB_uid')
linklink_merged['angle_manual'] = np.deg2rad(angle_difference(linklink_merged['dir1'], linklink_merged['dir2']))
linklink_merged['u_ij'] = get_relative_velocity(linklink_merged.u1, linklink_merged.u2, linklink_merged.angle)
linklink_merged['D_ij'], linklink_merged['p_i'], linklink_merged['p_j'] = get_collision_width(linklink_merged.u1,
                                                                                                 linklink_merged.u2,
                                                                                                 linklink_merged.b1,
                                                                                                 linklink_merged.b2,
                                                                                                 linklink_merged.l1,
                                                                                                 linklink_merged.l2,
                                                                                                 linklink_merged.angle)

linklink_merged['exposures_manual'] = linklink_merged.Q1 * linklink_merged.Q2 / (
        linklink_merged.u1 * linklink_merged.u2) * linklink_merged.u_ij * linklink_merged.D_ij / np.sin(
    linklink_merged.angle)
linklink_merged['events_i_manual'] = linklink_merged['exposures_manual'] * linklink_merged['p_i'] * linklink_merged[
    'ship_ship_factor_1']
linklink_merged['events_j_manual'] = linklink_merged['exposures_manual'] * linklink_merged['p_j'] * linklink_merged[
    'ship_ship_factor_2']

# Check if all relevant link-link combinations are taken into account:
link_traffic['merge_id'] = 0
ltm_df = link_traffic.merge(link_traffic, on='merge_id', suffixes=("_a", '_b'))
ltm_df['degrees'] = angle_difference(ltm_df['direction_a'], ltm_df['direction_b'])
ltm_df = ltm_df[(ltm_df['degrees'] < 170) & (ltm_df['degrees'] > 10) & (ltm_df.trafficuid_a < ltm_df.trafficuid_b)]
x = ltm_df.merge(linklink_exposures, left_on=['trafficuid_a', 'trafficuid_b'],
                 right_on=['trafficA_uid', 'trafficB_uid'], how='outer')
if x[x.trafficA_uid.isnull() | x.trafficuid_a.isnull()].shape[0] > 0:
    ok = False
    print("Some link link combinations are not taken into account")

if (linklink_merged['angle_manual'] / linklink_merged['angle'] - 1).abs().max() > 1e-2:
    ok = False
    print('Angle calculation not correct')
if (linklink_merged['exposures_manual'] / linklink_merged['exposures'] - 1).abs().max() > 1e-4:
    ok = False
    print('Exposure calculation not correct')
if (linklink_merged['p_i'] / linklink_merged['struck_chance_i'] - 1).abs().max() > 1e-4:
    ok = False
    print("Struck chance allocation not correct")
if (linklink_merged['events_i'] / linklink_merged['events_i_manual'] - 1).abs().max() > 1e-4:
    ok = False
    print("Events calculation not correct")

if ok:
    print('ok')
