"""Four SAMSON striking/struck figures with consistent, readable annotations."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle

OUTPUT_DIR = Path('samson/doc/source/theory/exposure_models/images/ship-ship-exposures')
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

LI, BI, SPEED_I, ANGLE_I = 200.0, 30.0, 10.0, 0.0
LJ, BJ = 130.0, 20.0

CASES = [dict(name='striking_struck_case1', speed_j=16.0, angle_j=0.5,
              contacts=[((-0.5, 0.5), (0.5, -0.5)), ((0.5, -0.5), (-0.5, 0.5)), ((0.5, -0.5), (0.5, 0.5))]),
         dict(name='striking_struck_case2', speed_j=9.7, angle_j=0.5,
              contacts=[((-0.5, -0.5), (0.5, -0.5)), ((0.5, 0.5), (-0.5, 0.5)), ((0.5, -0.5), (0.5, 0.5))]),
         dict(name='striking_struck_case3', speed_j=5.0, angle_j=0.5,
              contacts=[((-0.5, -0.5), (0.5, 0.5)), ((0.5, 0.5), (-0.5, -0.5)), ((0.5, -0.5), (0.5, 0.5))]),
         dict(name='striking_struck_case4', speed_j=12.0, angle_j=1.8,
              contacts=[((-0.5, -0.5), (0.5, -0.5)), ((0.5, 0.5), (-0.5, 0.5)), ((0.5, 0.5), (0.5, 0.5)),
                        ((0.5, -0.5), (0.5, -0.5))]), ]


def rotate(point, angle):
    c, s = np.cos(angle), np.sin(angle)
    return np.array([[c, -s], [s, c]]) @ np.asarray(point, dtype=float)


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def intersection(p, direction, q, other_direction):
    denominator = cross(direction, other_direction)
    if abs(denominator) < 1e-10:
        raise ValueError('Projection direction is parallel to projection axis')
    return p + cross(q - p, other_direction) / denominator * direction


def arrow(ax, p0, p1, color='black', scale=10, lw=1.4, both=True):
    ax.add_patch(
        FancyArrowPatch(p0, p1, arrowstyle='<->' if both else '->', mutation_scale=scale, color=color, linewidth=lw,
                        zorder=8, shrinkA=0, shrinkB=0))


def ship(ax, center, angle, length, beam, color):
    center = np.asarray(center, dtype=float)
    local = np.array([[-.5, -.5], [.3, -.5], [.5, -.2], [.5, .2], [.3, .5], [-.5, .5]]) * [length, beam]
    points = np.array([rotate(p, angle) + center for p in local])
    ax.add_patch(Polygon(points, closed=True, facecolor=color, alpha=.28, edgecolor=color, linewidth=1.5, zorder=3))
    # Restore the full dashed rectangular vessel envelope (not the bow polygon).
    corners = np.array([[-.5, -.5], [.5, -.5], [.5, .5], [-.5, .5], [-.5, -.5]]) * [length, beam]
    rectangle = np.array([rotate(c, angle) + center for c in corners])
    ax.plot(rectangle[:, 0], rectangle[:, 1], '--', color='black', alpha=.35, linewidth=1, zorder=4)
    ax._ship_envelopes.append(rectangle)
    cl0 = rotate([-.5 * length, 0], angle) + center
    cl1 = rotate([.5 * length, 0], angle) + center
    ax.plot([cl0[0], cl1[0]], [cl0[1], cl1[1]], '--', color='0.3', lw=1, zorder=4)
    return cl0, cl1


def segment_label(ax, p0, p1, text, color='black', side=1, distance=12, fontsize=13, along=0, **kwargs):
    """Offset labels in the local normal direction, not in global x/y."""
    v = np.asarray(p1) - p0
    length = np.linalg.norm(v)
    if length < 1e-8:
        return
    tangent = v / length
    normal = np.array([-tangent[1], tangent[0]])
    position = (np.asarray(p0) + np.asarray(p1)) / 2
    position += side * distance * normal + along * tangent
    ax.text(*position, text, color=color, fontsize=fontsize, ha='center', va='center', zorder=15, clip_on=False,
            **kwargs)


from matplotlib.patches import Arc


def velocity_triangle(ax, uj, uij):
    """Draw the velocity triangle with interior angle arcs and labels."""
    p0 = np.zeros(2)
    p1 = uij
    p2 = uj  # p1 + ui = uj

    vectors = [(p0, p1, "red", r"$\vec{u}_{ij}$"), (p1, p2, "green", r"$\vec{u}_i$"),
        (p0, p2, "blue", r"$\vec{u}_j$"), ]

    triangle_center = (p0 + p1 + p2) / 3

    for a, b, color, label in vectors:
        arrow(ax, a, b, color=color, both=False, scale=12, lw=1.8)

        direction = (b - a)
        direction /= np.linalg.norm(direction)

        normal = np.array([-direction[1], direction[0]])
        midpoint = (a + b) / 2

        # Select the side pointing away from the triangle.
        if np.dot(normal, midpoint - triangle_center) < 0:
            normal = -normal

        ax.annotate(label, xy=midpoint, xytext=14 * normal, textcoords="offset points", color=color, fontsize=13,
            ha="center", va="center", annotation_clip=False, )

    def draw_angle(vertex, a, b, label, radius):
        """Draw the smaller angle between two rays, inside the triangle."""
        v1 = a - vertex
        v2 = b - vertex

        d1 = v1 / np.linalg.norm(v1)
        d2 = v2 / np.linalg.norm(v2)

        theta1 = np.degrees(np.arctan2(d1[1], d1[0])) % 360
        theta2 = np.degrees(np.arctan2(d2[1], d2[0])) % 360

        # Select the smaller angular interval.
        sweep = (theta2 - theta1) % 360
        if sweep > 180:
            theta1, theta2 = theta2, theta1
            sweep = 360 - sweep

        # Place the label along the interior bisector.
        bisector = d1 + d2
        bisector /= np.linalg.norm(bisector)

        if sweep < 30:
            radius = 2 * radius
            pos = vertex + 1.3 * radius * bisector
        else:
            pos = vertex + 1.65 * radius * bisector
        arc = Arc(vertex, width=2 * radius, height=2 * radius, angle=0, theta1=theta1, theta2=theta1 + sweep,
                  color="black", linewidth=1, zorder=10, )
        ax.add_patch(arc)

        ax.text(*pos, label, fontsize=12, ha="center", va="center", zorder=11, )

    # Scale the arcs to the triangle dimensions.
    min_length = min(np.linalg.norm(p1 - p0), np.linalg.norm(p2 - p1), np.linalg.norm(p2 - p0), )
    radius = 0.18 * min_length

    draw_angle(p0, p1, p2, r"$\alpha$", radius)
    draw_angle(p1, p0, p2, r"$\beta$", radius)
    draw_angle(p2, p0, p1, r"$\theta$", radius)

    all_points = np.array([p0, p1, p2])
    lo, hi = all_points.min(axis=0), all_points.max(axis=0)
    span = max(*(hi - lo), 7.0)
    mid = (lo + hi) / 2

    ax.set_xlim(mid[0] - 0.75 * span, mid[0] + 0.75 * span)
    ax.set_ylim(mid[1] - 0.60 * span, mid[1] + 0.60 * span)
    ax.set_aspect("equal")
    ax.axis("off")


def draw_case(case):
    angle_j = case['angle_j']
    ui = SPEED_I * np.array([np.cos(ANGLE_I), np.sin(ANGLE_I)])
    uj = case['speed_j'] * np.array([np.cos(angle_j), np.sin(angle_j)])
    uij = uj - ui  # This sign convention is important.
    direction = uij / np.linalg.norm(uij)
    normal = np.array([-direction[1], direction[0]])

    fig = plt.figure(figsize=(12, 7.4))
    # Dedicated geometry panel and velocity panel avoid all mutual overlap.
    ax = fig.add_axes([.045, .075, .70, .85])
    vax = fig.add_axes([.735, .62, .26, .32])
    velocity_triangle(vax, uj, uij)
    ax._ship_envelopes = []

    ship_cl0, ship_cl1 = ship(ax, [0, 0], ANGLE_I, LI, BI, 'green')
    positions, centrelines = [], []
    for corner_i, corner_j in case['contacts']:
        pi = np.array(corner_i) * [LI, BI]
        pj = np.array(corner_j) * [LJ, BJ]
        position = pi - rotate(pj, angle_j - ANGLE_I)
        positions.append(position)
        centrelines.append(ship(ax, position, angle_j - ANGLE_I, LJ, BJ, 'blue'))

    # Projection axis normal to the relative velocity.
    axis_origin = 150 * direction

    def projected(point, shift=0):
        return intersection(np.asarray(point), direction, axis_origin, normal) + shift * direction

    # A finite axis based on projected data, rather than arbitrary huge bounds.
    projected_positions = [projected(p) for p in positions]
    axis_coords = [np.dot(p - axis_origin, normal) for p in projected_positions]
    amin, amax = min(axis_coords) - 55, max(axis_coords) + 55
    axis_a, axis_b = axis_origin + amin * normal, axis_origin + amax * normal
    ax.plot([axis_a[0], axis_b[0]], [axis_a[1], axis_b[1]], '--k', lw=1.2, zorder=1)

    projected_contacts = [projected(p, 10) for p in positions]
    for p, pp in zip(positions, projected_contacts):
        ax.plot([p[0], pp[0]], [p[1], pp[1]], '--r', lw=1.2, zorder=2)

    xa, xb = positions[:2]
    xa1, xb1 = projected_contacts[:2]
    if len(positions) == 3:
        xc1 = projected_contacts[2]
        spans = [(xa1, xc1, r'$D_{j\rightarrow i}$', 'blue', 1), (xc1, xb1, r'$D_{i\rightarrow j}$', 'green', 1)]
    else:
        xc1, xd1 = projected_contacts[2:]
        spans = [(xa1, xd1, r'$\bar D_{j\rightarrow i}$', 'blue', 1),
                 (xc1, xb1, r'$\bar D_{i\rightarrow j}$', 'green', 1),
                 (xc1, xd1, r'$D_{i\leftrightarrow j}$', 'darkorange', -1)]
    # Both attribution labels sit on the same outer side of their arrows.
    for a, b, label, color, side in spans:
        arrow(ax, a, b, color=color)
        segment_label(ax, a, b, label, color=color, side=side, distance=22, fontsize=14)

    # Total width at its own offset from the axis.
    dij0, dij1 = projected(xb, -10), projected(xa, -10)
    arrow(ax, dij0, dij1)
    segment_label(ax, dij0, dij1, r'$D_{ij}$', side=1, distance=12, fontsize=14, along=-15)

    segment_origins = [xa, centrelines[0][1], ship_cl0, ship_cl1, centrelines[1][0], xb]
    points = [projected(p, -45) for p in segment_origins]
    for origin, end in zip(segment_origins[1:5], points[1:5]):
        ax.plot([origin[0], end[0]], [origin[1], end[1]], '--', color='0.55', lw=1.1, zorder=2)
    for k, (p0, p1) in enumerate(zip(points[:-1], points[1:]), start=1):
        arrow(ax, p0, p1, scale=6, lw=1.0)
        # Consistent side of the dimension chain for D1 through D5.
        segment_label(ax, p0, p1, rf'$D_{{{k}}}$', side=1, distance=11, fontsize=11)

    ax.text(0, 24, r'$i$', fontsize=15, ha='center')

    # Relative-velocity arrow on the actual geometry, away from the ship hull.
    # Direction is exactly uj - ui, matching the red vector in the inset.
    geometry = np.vstack(
        [np.array(positions), np.array([ship_cl0, ship_cl1]), np.array([axis_a, axis_b]), np.array(points)])
    xlo, ylo = geometry.min(axis=0)
    xhi, yhi = geometry.max(axis=0)
    width, height = xhi - xlo, yhi - ylo
    start = np.array([xlo + .10 * width, ylo - 45])
    end = start + 85 * direction
    arrow(ax, start, end, color='red', both=False, scale=14, lw=2.0)
    segment_label(ax, start, end, r'$\vec{u}_{ij}$', color='red', distance=16, fontsize=15)

    # Include every corner of every complete ship envelope in the limits.
    bounds = np.vstack([geometry, start, end, *ax._ship_envelopes])
    lo, hi = bounds.min(axis=0), bounds.max(axis=0)
    margin = np.array([55., 55.])
    ax.set_xlim(lo[0] - margin[0], hi[0] + margin[0])
    ax.set_ylim(lo[1] - margin[1], hi[1] + margin[1])
    ax.set_aspect('equal', adjustable='box')
    ax.set_xticks([])
    ax.set_yticks([])
    # One outer border around BOTH the geometry and velocity triangle.
    for spine in ax.spines.values():
        spine.set_visible(False)
    fig.add_artist(
        Rectangle((.012, .02), .976, .96, transform=fig.transFigure, fill=False, edgecolor='black', linewidth=.8,
                  zorder=30, clip_on=False))

    path = OUTPUT_DIR / f"{case['name']}.svg"
    fig.savefig(path, format='svg', bbox_inches='tight', pad_inches=.2)
    plt.close(fig)
    print(f'Saved {path}')


for case in CASES:
    draw_case(case)
