import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
import shapely.geometry as sg
from matplotlib.patches import Arc


def tangent_geometry(center, radius, extra_width, u, line, length=100):
    n = np.array([-u[1], u[0]])

    r_eff = radius + extra_width

    p1 = center + r_eff * n
    p2 = center - r_eff * n

    t1 = sg.LineString([p1, p1 + length * u])
    t2 = sg.LineString([p2, p2 + length * u])

    q1 = t1.intersection(line)
    q2 = t2.intersection(line)

    return {"p1": p1, "p2": p2, "q1": q1, "q2": q2, "t1": sg.LineString([p1, q1]), "t2": sg.LineString([p2, q2]), }


fig, [ax_cell, ax_link] = plt.subplots(1, 2, figsize=(16, 8))

# -----------------------------------------------------------------------------
# Geometry
# -----------------------------------------------------------------------------
circle_center = np.array([10, 80])
circle_radius = 8
ship_length = 10
cell = np.array([70, 0])

d_o = 16.0

radius = d_o / 2
radius_eff = radius + ship_length / 2

# vector from cell to object
r = circle_center - cell
R = np.linalg.norm(r)

u = r / R
n = np.array([-u[1], u[0]])

# object width endpoints
p1 = circle_center + radius * n
p2 = circle_center - radius * n

# effective width endpoints
p1e = circle_center + radius_eff * n
p2e = circle_center - radius_eff * n

# central angle
alpha0 = np.arctan2(r[1], r[0])

# tangent half angles
half_angle_o = np.arctan(radius / R)
half_angle_eff = np.arctan(radius_eff / R)

# tangent ray directions
angles_o = [alpha0 - half_angle_o, alpha0 + half_angle_o, ]

angles_eff = [alpha0 - half_angle_eff, alpha0 + half_angle_eff, ]

# -----------------------------------------------------------------------------
# Figure
# -----------------------------------------------------------------------------

# object
circle = sg.Point(circle_center).buffer(radius)
# gpd.GeoSeries([circle]).boundary.plot(ax=ax_cell, color="black")
# gpd.GeoSeries([circle]).plot(ax=ax_cell, facecolor="lightgray", edgecolor="black", alpha=0.3, )

# original tangents
for a in angles_o:
    ax_cell.plot([cell[0], cell[0] + 100 * np.cos(a)], [cell[1], cell[1] + 100 * np.sin(a)], color="red", lw=2, )

# effective tangents
for a in angles_eff:
    ax_cell.plot([cell[0], cell[0] + 100 * np.cos(a)], [cell[1], cell[1] + 100 * np.sin(a)], color="tab:blue", lw=2,
                 linestyle="--", )

ax_cell.scatter(*cell)

# -----------------------------------------------------------------------------
# d_O(alpha)
# -----------------------------------------------------------------------------

ax_cell.annotate("", xy=p1, xytext=p2, arrowprops=dict(arrowstyle="<->", lw=1.5, color="black", ), )

angle_width = np.degrees(np.arctan2(p2[1] - p1[1], p2[0] - p1[0], ))

mid_d = 0.5 * (p1 + p2) + 2 * u

ax_cell.text(mid_d[0], mid_d[1], r"$d_O(C)$", rotation=angle_width, fontsize=14, ha="center", va="center", )

# -----------------------------------------------------------------------------
# Ls/2 extensions
# -----------------------------------------------------------------------------

for p, pe in [(p1, p1e), (p2, p2e)]:
    ax_cell.annotate("", xy=p, xytext=pe, arrowprops=dict(arrowstyle="<->", color="tab:blue", lw=1.5, ), )

    m = 0.5 * (p + pe) + 2 * u

    ax_cell.text(m[0], m[1], r"$L_s/2$", fontsize=10, rotation=angle_width, ha="center", va="center", )

ax_cell.annotate("", cell, circle_center, arrowprops=dict(arrowstyle="<->", color='black', alpha=0.3, lw=1.5))
r_loc = (0.3 * cell + 0.7 * circle_center)
ax_cell.text(r_loc[0], r_loc[1] + 0.5, r"$R$", fontsize=12, rotation=angle_width - 90)

# -----------------------------------------------------------------------------
# Angular arcs
# -----------------------------------------------------------------------------

alpha_min = np.degrees(alpha0 - half_angle_o)
alpha_max = np.degrees(alpha0 + half_angle_o)

alpha_min_eff = np.degrees(alpha0 - half_angle_eff)
alpha_max_eff = np.degrees(alpha0 + half_angle_eff)
r_o = 74
r_eff = 94
arc_o = Arc(cell, width=r_o, height=r_o, theta1=alpha_min, theta2=alpha_max, color="red", lw=2, )

arc_eff = Arc(cell, width=r_eff, height=r_eff, theta1=alpha_min_eff, theta2=alpha_max_eff, color="tab:blue", lw=2,
              linestyle="--", )

ax_cell.add_patch(arc_o)
ax_cell.add_patch(arc_eff)

# arc labels
x = cell + 2 * u
ax_cell.text(x[0] + 0.5 * r_o * np.cos(alpha0), x[1] + 0.5 * r_o * np.sin(alpha0), r"$\Delta\alpha_O$", color="red",
             fontsize=12, ha="center", va="center", rotation=angle_width, )

ax_cell.text(x[0] + 0.5 * r_eff * np.cos(alpha0), x[1] + 0.5 * r_eff * np.sin(alpha0), r"$\Delta\alpha_{\mathrm{eff}}$",
             color="tab:blue", fontsize=12, ha="center", va="center", rotation=angle_width, )

# -----------------------------------------------------------------------------
# Labels
# -----------------------------------------------------------------------------

# ax_cell.text(circle_center[0] + 6, circle_center[1] + 6, r"$O$", fontsize=14, )
ax_cell.text(3, 86, r"$O$", fontsize=12, ha="center", )

ax_cell.text(cell[0] - 3, cell[1] - 3, r"$C$", fontsize=14, )

# -----------------------------------------------------------------------------
# link
# -----------------------------------------------------------------------------


circle = sg.Point(circle_center).buffer(circle_radius)

line = sg.LineString([[0, 0], [80, 80]])
alpha = 300  # degrees

# direction vector
a = np.deg2rad(alpha)
u = np.array([np.cos(a), np.sin(a)])

g0 = tangent_geometry(np.asarray(circle_center), circle_radius, 0, u, line, )
g1 = tangent_geometry(np.asarray(circle_center), circle_radius, ship_length / 2, u, line, )

# gpd.GeoSeries([circle]).boundary.plot(ax=ax_link, color="black")
# gpd.GeoSeries([circle]).plot(ax=ax_link, facecolor="lightgray", edgecolor="black", alpha=0.3, )
gpd.GeoSeries([g0['t1'], g0['t2']]).plot(ax=ax_link, color="red")
gpd.GeoSeries([g1['t1'], g1['t2']]).plot(ax=ax_link, color="blue", linestyle="--", )
gpd.GeoSeries([line]).plot(ax=ax_link)
# gpd.GeoSeries([d_alpha_line]).plot(ax=ax)


# label on the arrow
ax_link.text(circle_center[0] - 1.5 * u[0], circle_center[1] - 1.5 * u[1], r"$d_O(\alpha)$", fontsize=14,
             rotation=alpha + 90, rotation_mode="anchor", ha="center", va="center", )

# double arrow showing projection width
ax_link.annotate("", xy=g0['p1'], xytext=g0['p2'], arrowprops=dict(arrowstyle="<->", lw=1.5), )
ax_link.annotate("", xy=g0['p1'], xytext=g1['p1'], arrowprops=dict(arrowstyle="<->", color="tab:blue", lw=1.5, ))
ax_link.annotate("", xy=g0['p2'], xytext=g1['p2'], arrowprops=dict(arrowstyle="<->", color="tab:blue", lw=1.5, ))

for key in ['p1', 'p2']:
    ship_length_center = 0.5 * (g0[key] + g1[key])
    ax_link.text(ship_length_center[0] - 1.5 * u[0], ship_length_center[1] - 1.5 * u[1], r"$L_s/2$", fontsize=10,
                 rotation=alpha + 90, rotation_mode="anchor", ha="center", va="center", )

s0 = sg.LineString([g0["q1"], g0["q2"]])
se = sg.LineString([g1["q1"], g1["q2"]])

gpd.GeoSeries([s0]).plot(ax=ax_link, color="red", lw=3)
gpd.GeoSeries([se]).plot(ax=ax_link, color="tab:blue", lw=8, alpha=0.15, )

eff_center = circle_center + np.array([10, 8])

q1 = np.asarray(g0["q1"].coords[0])
q2 = np.asarray(g0["q2"].coords[0])

q1l = np.asarray(g1["q1"].coords[0])
q2l = np.asarray(g1["q2"].coords[0])

mid_s0 = 0.5 * (q1 + q2)
mid_se = 0.5 * (q1l + q2l)

angle_link = 45

offset = 2

ax_link.text(mid_s0[0] - offset, mid_s0[1] + offset, r"$S_O$", color="red", fontsize=12, rotation=angle_link,
             ha="center", va="center", bbox=dict(facecolor="white", edgecolor="none", alpha=0.8), )

ax_link.text(mid_se[0] + offset, mid_se[1] - offset, r"$S_{\mathrm{eff}}$", color="tab:blue", fontsize=12,
             rotation=angle_link, ha="center", va="center", )

end = np.array([30, 80])
start = end + 12 * u

ax_link.annotate("", xy=end, xytext=start, arrowprops=dict(arrowstyle="->", color="black", lw=1.5, ), )
ax_link.text(end[0] + 1, end[1], r"$\alpha$", fontsize=12, )

ax_link.text(3, 86, r"$O$", fontsize=12, ha="center", )

ax_link.text(60, 64, r"Link $L$", fontsize=13, rotation=45, )

poly_link = np.array([[10.0, 88.0], [17.2, 83.0], [14.0, 74.0], [5.5, 72.0], [2.0, 81.0], ])
polygon_link = gpd.GeoSeries([sg.Polygon(poly_link)])
polygon_link.boundary.plot(ax=ax_link, color="black")
polygon_link.plot(ax=ax_link, facecolor="lightgray", edgecolor="black", alpha=0.3, )

poly_cell = np.array([g0["p1"], [10.0, 88.0], g0["p2"], [8, 72.0], [14.0, 74.0], ])
polygon_cell = gpd.GeoSeries([sg.Polygon(poly_cell)])
polygon_cell.boundary.plot(ax=ax_cell, color="black")
polygon_cell.plot(ax=ax_cell, facecolor="lightgray", edgecolor="black", alpha=0.3, )

# -----------------------------------------------------------------------------
# Styling
# -----------------------------------------------------------------------------

for ax in [ax_link, ax_cell]:
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel("")
    ax.set_ylabel("")
    ax.set_xlim(-10, 100)
    ax.set_ylim(-10, 100)

ax_cell.set_title("(a) Cell-object collision model", fontsize=14, fontweight="bold", pad=15, )

ax_link.set_title("(b) Link-object collision model", fontsize=14, fontweight="bold", pad=15, )

# FOrmulas
ax_cell.text(30, -5, (r"$d_{\mathrm{eff}}(C)=d_O(C)+L_s$"
                      "\n"
                      r"$\Delta\alpha_{\mathrm{eff}}"
                      r"=2\arctan\!\left(\frac{d_{\mathrm{eff}}(C)}{2R}\right)$"
                      "\n"
                      r"$\Delta\alpha_{\mathrm{eff}}"
                      r"\approx"
                      r"\Delta\alpha_O"
                      r"\frac{d_{\mathrm{eff}}(C)}{d_O(C)}$"), fontsize=11,
             bbox=dict(facecolor="white", edgecolor="black", alpha=0.90, ), )

ax_link.text(30, -5, (r"$d_{\mathrm{eff}}(\alpha)=d_O(\alpha)+L_s$"
                      "\n"
                      r"$S_{\mathrm{eff}}"
                      r"="
                      r"S_O"
                      r"\frac{d_{\mathrm{eff}}(\alpha)}{d_O(\alpha)}$"), fontsize=11,
             bbox=dict(facecolor="white", edgecolor="black", alpha=0.90, ), )

fig.suptitle("Incorporating Ship Length into Ship-Object Collision Geometry", fontsize=18, fontweight="bold", )

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig('samson/doc/source/guidance/images/ship_object_dimensions.svg')
plt.close(fig)
