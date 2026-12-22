import math

import matplotlib.pyplot as plt
import numpy as np


def computeIntersection(linkStart, linkDir, projectionStart, projectionDir):
    detInv = projectionDir[0] * linkDir[1] - linkDir[0] * projectionDir[1]
    det = 1.0 / detInv
    b0 = projectionStart[0] - linkStart[0]
    b1 = projectionStart[1] - linkStart[1]
    result = np.zeros(2)
    result[0] = det * (projectionDir[0] * b1 - projectionDir[1] * b0)
    result[1] = det * (linkDir[0] * b1 - linkDir[1] * b0)
    return result


# Object definition
O_x = np.array([0.0, 2.0, -0.5, -1.0, 0.0])
O_y = np.array([0.0, 2.0, 3.0, 2.0, 0.0])

# Link definition
L_x = np.array([-2.0, 3.0])
L_y = np.array([-3.0, -4.0])

# Rays
dir0 = np.array([O_x[1] - L_x[0], O_y[1] - L_y[0]])
dir1 = np.array([O_x[0] - L_x[1], O_y[0] - L_y[1]])
R0_x = np.array([L_x[0], L_x[0] + dir0[0] * 1.2])
R0_y = np.array([L_y[0], L_y[0] + dir0[1] * 1.2])
R1_x = np.array([L_x[1], L_x[1] + dir1[0] * 1.6])
R1_y = np.array([L_y[1], L_y[1] + dir1[1] * 1.6])
angle0 = math.atan2(dir0[1], dir0[0])
angle1 = math.atan2(dir1[1], dir1[0])

angles = np.array(
    [0.96963007, 1.05393199, 1.1620792, 1.31138105, 1.45983722, 1.46077172, 1.50577925, 1.54173108, 1.65770043,
     2.01785759])

thetamid = 0.5 * (angles[-2] + angles[-1])

# Third figure, projection
fig, [ax, ax2] = plt.subplots(1, 2, figsize=(12, 6))

# lines from object to link


linkStart = np.array([L_x[0], L_y[0]])
linkDir = np.array([L_x[1] - L_x[0], L_y[1] - L_y[0]])
linkDir /= np.linalg.norm(linkDir)
projectionDir = - np.array([np.cos(thetamid), np.sin(thetamid)])

projection_starts = [(O_x[i], O_y[i]) for i in [1, -2]]

# double arrow showing projection width

p0 = np.array(projection_starts[0])
p1 = np.array(projection_starts[1])

normal = np.array([-projectionDir[1], projectionDir[0]])
normal /= np.linalg.norm(normal)

# midpoint between the two boundary vertices
mid = 0.5 * (p0 + p1)

# width measured perpendicular to projection direction
width = abs(np.dot(p1 - p0, normal))

a = mid - 0.5 * width * normal + projectionDir
b = mid + 0.5 * width * normal + projectionDir

text_loc = mid + 0.8 * projectionDir

## Axis 2
target_point_list = []
for projectionStart in projection_starts:
    result = computeIntersection(linkStart, linkDir, projectionStart, projectionDir)
    targetPoint = projectionStart + projectionDir * result[1]
    target_point_list.append(targetPoint)
    ax2.plot([projectionStart[0], targetPoint[0]], [projectionStart[1], targetPoint[1]], '--k')
    ax2.plot(targetPoint[0], targetPoint[1], 'ok')
ax2.plot(L_x[0], L_y[0], 'ok')
ax2.plot(L_x[1], L_y[1], 'ok')
ax2.annotate("", xy=a, xytext=b, arrowprops=dict(arrowstyle="<->", lw=1.5), )
ax2.annotate("", xy=target_point_list[0], xytext=target_point_list[1],
             arrowprops=dict(arrowstyle="<->", lw=3.5, color="tab:blue", alpha=0.5, ), )
ax2.text(text_loc[0], text_loc[1], r"$d_O(\alpha)$", fontsize=14, rotation_mode="anchor", ha="center", va="center", )
ax2.plot(O_x, O_y)
ax2.plot(L_x, L_y)
ax2.text(2.0, -3.5, "$S_k$", fontsize=12, color='m')
# ax2.text(0.8, -1.3, "$D_{0s}$", fontsize=12, color='m')
# ax2.text(2.4, -1.3, "$D_{1s}$", fontsize=12, color='m')
ax2.quiver(4.0, -3.0, 3.0 * math.cos(thetamid), 3.0 * math.sin(thetamid), angles='xy', scale_units='xy', scale=1,
           color='black')
ax2.text(3.6, -1.3, r"$\alpha$")

# Original picture
ax.plot(O_x, O_y)
ax.plot(L_x, L_y)

targetpoint_tmp = np.array([])
crosspoint_tmp = np.array([])
for i in np.array([0, 2, 3]):
    projectionStart = (O_x[i], O_y[i])
    result = computeIntersection(linkStart, linkDir, projectionStart, projectionDir)
    targetPoint = projectionStart + projectionDir * result[1]
    ax.plot(targetPoint[0], targetPoint[1], 'ok')
    if i == 2:
        ostart = [O_x[0], O_y[0]]
        odir = np.array([O_x[1] - O_x[0], O_y[1] - O_y[0]])
        odir /= np.linalg.norm(odir)
        result = computeIntersection(targetPoint, -projectionDir, ostart, odir)
        crosspoint = ostart + odir * result[1]
        targetpoint_tmp = targetPoint
        crosspoint_tmp = crosspoint
        ax.plot([targetPoint[0], crosspoint[0]], [targetPoint[1], crosspoint[1]], '--m')
        ax.plot(crosspoint[0], crosspoint[1], 'or')
        ax.plot([ostart[0], crosspoint[0]], [ostart[1], crosspoint[1]], '-r')
ax.plot(L_x[0], L_y[0], 'ok')
ax.plot(L_x[1], L_y[1], 'ok')

for i in np.array([0, 3]):
    projectionStart = (O_x[i], O_y[i])
    result = computeIntersection(linkStart, linkDir, projectionStart, projectionDir)
    targetPoint = projectionStart + projectionDir * result[1]
    ax.plot([projectionStart[0], targetPoint[0]], [projectionStart[1], targetPoint[1]], '--k')
    ax.plot(projectionStart[0], projectionStart[1], 'or')
ax.plot(L_x[0], L_y[0], 'ok')
ax.plot(L_x[1], L_y[1], 'ok')

ax.plot([O_x[3], O_x[0]], [O_y[3], O_y[0]], '-r')

linkEnd = np.array([L_x[1], L_y[1]])
ostart = [O_x[0], O_y[0]]
odir = np.array([O_x[1] - O_x[0], O_y[1] - O_y[0]])
odir /= np.linalg.norm(odir)
result = computeIntersection(linkEnd, -projectionDir, ostart, odir)
crosspoint = ostart + odir * result[1]
ax.plot([linkEnd[0], crosspoint[0]], [linkEnd[1], crosspoint[1]], '--m')
ax.plot(crosspoint[0], crosspoint[1], 'or')
ax.plot([crosspoint_tmp[0], crosspoint[0]], [crosspoint_tmp[1], crosspoint[1]], '-r')
ax.plot([targetpoint_tmp[0], linkEnd[0]], [targetpoint_tmp[1], linkEnd[1]], '-m')

ax.text(2.0, -3.5, "$S_k$", fontsize=12, color='m')
ax.text(0.8, -1.3, "$D_{0s}$", fontsize=12, color='m')
ax.text(2.4, -1.3, "$D_{1s}$", fontsize=12, color='m')
ax.quiver(4.0, -3.0, 3.0 * math.cos(thetamid), 3.0 * math.sin(thetamid), angles='xy', scale_units='xy', scale=1,
           color='black')
ax.text(3.6, -1.3, r"$\alpha$")

for my_ax in [ax, ax2]:
    my_ax.axis('equal')
    my_ax.set_xticks([])
    my_ax.set_yticks([])
    my_ax.set_xlabel("")
    my_ax.set_ylabel("")


ax.set_title("SAMSON internal link segment creation")
ax2.set_title("Approximation of link segments")
fig.savefig('samson/doc/source/guidance/images/link_object_rays.svg')
plt.close()
