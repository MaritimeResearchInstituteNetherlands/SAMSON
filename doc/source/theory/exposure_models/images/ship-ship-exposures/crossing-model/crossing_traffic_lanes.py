import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
import shapely
from matplotlib.patches import FancyArrowPatch
from shapely.affinity import rotate
from shapely.geometry import LineString


def create_traffic_flow(center, length, width, spacing, angle_deg=0.0, ):
    n = int(np.ceil(width / spacing))
    offsets = np.arange(-n, n + 1) * spacing
    lines = []

    for offset in offsets:
        line = LineString([(-length / 2, offset), (length / 2, offset), ])
        line = rotate(line, angle_deg, origin=(0, 0), use_radians=False, )
        dx, dy = center
        line = LineString([(x + dx, y + dy) for x, y in line.coords])
        lines.append(line)

    return gpd.GeoSeries(lines)


def create_traffic_distribution(center, length, width, angle_deg, sigma_factor=0.25, amplitude_factor=0.4, n=200, ):
    """
    Create a Gaussian traffic distribution attached to the start
    of a traffic flow.

    Parameters
    ----------
    center : tuple
        Center of traffic flow.
    length : float
        Length of traffic flow.
    width : float
        Width of traffic flow.
    angle_deg : float
        Flow direction.
    sigma_factor : float
        Sigma as fraction of width.
    amplitude_factor : float
        Maximum Gaussian extension as fraction of width.
    """

    theta = np.radians(angle_deg)

    # Along-track direction
    ux = np.cos(theta)
    uy = np.sin(theta)

    # Cross-track direction
    vx = -np.sin(theta)
    vy = np.cos(theta)

    # Start of centerline
    x0 = center[0] - 0.5 * length * ux
    y0 = center[1] - 0.5 * length * uy

    # Coordinate perpendicular to flow
    s = np.linspace(-width / 2, width / 2, n)

    sigma = sigma_factor * width

    pdf = np.exp(-(s ** 2) / (2 * sigma ** 2))
    pdf /= pdf.max()

    amp = amplitude_factor * width

    x = x0 + amp * pdf * ux + s * vx
    y = y0 + amp * pdf * uy + s * vy

    return LineString(np.column_stack([x, y]))


fig, ax = plt.subplots(figsize=(8, 6))
theta_deg = 45 + 90
theta = np.deg2rad(theta_deg)
lane_width = 0.15
# traffic flows
flow1 = create_traffic_flow(center=(5, 5), length=8, width=1.5, spacing=lane_width, angle_deg=0, )
flow2 = create_traffic_flow(center=(5, 5), length=8, width=1.2, spacing=lane_width, angle_deg=theta_deg, )

flow1.plot(ax=ax, color="k", linestyle="--", linewidth=0.5, figsize=(8, 8), )
flow2.plot(ax=ax, color="k", linestyle="--", linewidth=0.5, )
gpd.GeoSeries([flow1.unary_union.intersection(flow2.unary_union)]).convex_hull.boundary.plot(ax=ax, color='black')
flow1.iloc[[0, -1]].plot(ax=ax, color='k', linewidth=0.5)
flow2.iloc[[0, -1]].plot(ax=ax, color='k', linewidth=0.5)

centerline1 = flow1.loc[int(flow1.shape[0] / 2)]
centerline2 = flow2.loc[int(flow2.shape[0] / 2)]

ax.annotate("", xy=centerline1.coords[0], xytext=centerline1.coords[1],
            arrowprops=dict(arrowstyle="<-", connectionstyle="arc3", lw=2.5))
ax.annotate("", xy=centerline2.coords[0], xytext=centerline2.coords[1],
            arrowprops=dict(arrowstyle="<-", connectionstyle="arc3", lw=2.5))

# ============================================================
# STRIP du
# ============================================================
u_strip_start = 15
v_strip_start = 5
du_strip = flow1.iloc[[u_strip_start, u_strip_start + 1]].unary_union.convex_hull
dv_strip = flow2.iloc[[v_strip_start, v_strip_start + 1]].unary_union.convex_hull
gpd.GeoSeries([du_strip]).plot(ax=ax, color='tab:blue', alpha=0.25)
gpd.GeoSeries([dv_strip]).plot(ax=ax, color='tab:red', alpha=0.25)
x, y = flow1.iloc[u_strip_start].line_interpolate_point(7).coords[0]
ax.text(x, y + lane_width, r"$du$", color="tab:blue", )
x, y = flow2.iloc[v_strip_start].line_interpolate_point(7).coords[0]
ax.text(x, y, r"$dv$", color="tab:red", )
# ------------------------------------------------------------
# Left distribution n1
# ------------------------------------------------------------
# Distribution attached to u measurement

u_point = np.array([1.5, 5.0])

y = np.linspace(-1.5, 1.5, 400)
pdf = np.exp(-0.5 * (y / 0.45) ** 2)
pdf /= pdf.max()

xpdf = u_point[0] + 1.0 * pdf

ax.plot(xpdf, u_point[1] + y, color="navy", lw=1.5, )

ax.text(u_point[0] - 0.8, u_point[1] + lane_width, r"$f_i$", fontsize=14, )

u_center = np.array([1.5, 5.0])
u_lane = np.array([1.5, du_strip.centroid.y + lane_width / 2, ])
ax.annotate("", xy=u_lane, xytext=u_center, arrowprops=dict(arrowstyle="<->", lw=1.2, color="black", ), )
ax.text(1.58, (u_center[1] + u_lane[1]) / 2, r"$u$", fontsize=14, va="center", )

dA = du_strip.intersection(dv_strip)
gpd.GeoSeries([dA]).plot(ax=ax, color="0.4", alpha=0.7, zorder=10, )
ax.text(dA.centroid.x, dA.centroid.y, r"$dA$", fontsize=12, ha="left", va='bottom')
# ------------------------------------------------------------
# Right distribution n2
# ------------------------------------------------------------
# ============================================================
# Distribution attached to centerline2
# ============================================================

# Position where the distribution is shown
v_distance = 0.5
dist_pt = np.array(shapely.line_interpolate_point(centerline2, v_distance, ).coords[0])
tangent = np.array([np.cos(theta), np.sin(theta), ])
normal = np.array([-np.sin(theta), np.cos(theta), ])
s = np.linspace(-1.2, 1.2, 400)

pdf = np.exp(-0.5 * (s / 0.4) ** 2)
pdf /= pdf.max()
scale = 0.8
pts = (dist_pt + np.outer(pdf * scale, tangent) + np.outer(s, normal))

ax.plot(pts[:, 0], pts[:, 1], color="navy", lw=1.5, )

ax.text(dist_pt[0] + 0.5, dist_pt[1] - 0.2, r"$f_j$", fontsize=14, )

normal = np.array([-np.sin(theta), np.cos(theta), ])
base = shapely.line_interpolate_point(centerline2, v_distance).coords[0]
v_offset = shapely.distance(shapely.Point(base), centerline2, )
v_lane = base - normal * 0.45
ax.annotate("", xy=v_lane, xytext=base, arrowprops=dict(arrowstyle="<->", lw=1.2, color="black", ), )
mid = 0.5 * (base + v_lane)
ax.text(mid[0] - 0.2, mid[1], r"$v$", fontsize=14, )

# ------------------------------------------------------------
# Angle alpha
# ------------------------------------------------------------
pos_a = shapely.line_interpolate_point(flow1.iloc[0], 3.1).coords[0]
pos_b = shapely.line_interpolate_point(flow2.iloc[-1], 2.5).coords[0]
arc = FancyArrowPatch(pos_a, pos_b, connectionstyle=f"arc3,rad=0.5", arrowstyle="-|>", mutation_scale=18, lw=1.5,
                      color="k", )

ax.add_patch(arc)
x, y = (np.array(pos_a) + np.array([pos_b])).flatten() / 2
ax.text(x, y, r"$\theta$", fontsize=14, va='center')

# ------------------------------------------------------------
# Layout
# ------------------------------------------------------------
ax.set_xlim(0, 10.5)
ax.set_ylim(1.5, 9.2)
ax.set_aspect("equal")
ax.axis("off")

plt.tight_layout()
plt.savefig('samson/doc/source/theory/exposure_models/images/ship-ship-exposures/crossing_traffic_lanes.svg')
plt.close(fig)
