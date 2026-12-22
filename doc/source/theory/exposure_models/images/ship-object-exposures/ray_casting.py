import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Wedge

plt.close('all')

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

# First figure
fig, [ax, ax2] = plt.subplots(1, 2, figsize=(12, 6))
ax.plot(O_x, O_y)
ax.plot(L_x, L_y)
ax.axis('equal')
ax.legend(["Object", "Link", "bounds"])
ax.plot(R0_x, R0_y, '--r')
ax.plot(R1_x, R1_y, '--r')

# Replot bounds
B0_x = np.array([0.0, np.cos(angle0)])
B0_y = np.array([0.0, np.sin(angle0)])
B1_x = np.array([0.0, np.cos(angle1)])
B1_y = np.array([0.0, np.sin(angle1)])

angles = np.array(
    [0.96963007, 1.05393199, 1.1620792, 1.31138105, 1.45983722, 1.46077172, 1.50577925, 1.54173108, 1.65770043,
     2.01785759])

wedge = Wedge(center=(0, 0), r=1, theta1=angle0 * 360 / (2.0 * np.pi), theta2=angle1 * 360 / (2.0 * np.pi),
              edgecolor='red', facecolor='red', alpha=0.25)

wedge2 = Wedge(center=(0, 0), r=1, theta1=angles[-2] * 360 / (2.0 * np.pi), theta2=angles[-1] * 360 / (2.0 * np.pi),
               edgecolor='black', facecolor='black', alpha=0.25)
thetamid = 0.5 * (angles[-2] + angles[-1])

# Second figure
t = np.linspace(0, 2.0 * np.pi, 100)
ax2.plot(np.cos(t), np.sin(t))
for angle in angles:
    ax2.plot([0.0, np.cos(angle)], [0.0, np.sin(angle)], '--k')
ax2.add_patch(wedge)
ax2.add_patch(wedge2)
ax2.quiver(0, 0, 1.13 * math.cos(thetamid), 1.13 * math.sin(thetamid), angles='xy', scale_units='xy', scale=1,
           color='black')
ax2.plot(B0_x, B0_y, "-r")
ax2.plot(B1_x, B1_y, "-r")
ax2.text(0.7, 0.75, r"$\theta_0$", fontsize="24")
ax2.text(-0.8, 0.8, r"$\theta_1$", fontsize="24")
ax2.axis('equal')

for my_ax in [ax, ax2]:
    my_ax.set_xticks([])
    my_ax.set_yticks([])
    my_ax.set_xlabel("")
    my_ax.set_ylabel("")

ax.set_title("Finding the direction interval")
ax2.set_title("Binning the direction interval")
fig.savefig('samson/doc/source/theory/exposure_models/images/ship-object-exposures/finding_the_angles.svg')
plt.close()

# Third figure, projection
fig, [ax, ax2] = plt.subplots(1, 2, figsize=(12, 6))


# lines from object to link
def computeIntersection(linkStart, linkDir, projectionStart, projectionDir):
    detInv = projectionDir[0] * linkDir[1] - linkDir[0] * projectionDir[1]
    det = 1.0 / detInv
    b0 = projectionStart[0] - linkStart[0]
    b1 = projectionStart[1] - linkStart[1]
    result = np.zeros(2)
    result[0] = det * (projectionDir[0] * b1 - projectionDir[1] * b0)
    result[1] = det * (linkDir[0] * b1 - linkDir[1] * b0)
    return result


linkStart = np.array([L_x[0], L_y[0]])
linkDir = np.array([L_x[1] - L_x[0], L_y[1] - L_y[0]])
linkDir /= np.linalg.norm(linkDir)
projectionDir = - np.array([np.cos(thetamid), np.sin(thetamid)])

for i in range(len(O_x)):
    projectionStart = (O_x[i], O_y[i])
    result = computeIntersection(linkStart, linkDir, projectionStart, projectionDir)
    targetPoint = projectionStart + projectionDir * result[1]
    ax.plot([projectionStart[0], targetPoint[0]], [projectionStart[1], targetPoint[1]], '--k')
    ax.plot(targetPoint[0], targetPoint[1], 'ok')
ax.plot(L_x[0], L_y[0], 'ok')
ax.plot(L_x[1], L_y[1], 'ok')

ax.plot(O_x, O_y)
ax.plot(L_x, L_y)
# ax.quiver(4.0, -3.0, 3.0 * math.cos(thetamid), 3.0 * math.sin(thetamid), angles='xy', scale_units='xy', scale=1, color='black')
ax.quiver(2.41, 2.78, -3.0 * math.cos(thetamid), -3.0 * math.sin(thetamid), angles='xy', scale_units='xy', scale=1,
          color='black')
ax.axis('equal')

ax2.plot(O_x, O_y)
ax2.plot(L_x, L_y)

targetpoint_tmp = np.array([])
crosspoint_tmp = np.array([])
for i in np.array([0, 2, 3]):
    projectionStart = (O_x[i], O_y[i])
    result = computeIntersection(linkStart, linkDir, projectionStart, projectionDir)
    targetPoint = projectionStart + projectionDir * result[1]
    ax2.plot(targetPoint[0], targetPoint[1], 'ok')
    if i == 2:
        ostart = [O_x[0], O_y[0]]
        odir = np.array([O_x[1] - O_x[0], O_y[1] - O_y[0]])
        odir /= np.linalg.norm(odir)
        result = computeIntersection(targetPoint, -projectionDir, ostart, odir)
        crosspoint = ostart + odir * result[1]
        targetpoint_tmp = targetPoint
        crosspoint_tmp = crosspoint
        ax2.plot([targetPoint[0], crosspoint[0]], [targetPoint[1], crosspoint[1]], '--m')
        ax2.plot(crosspoint[0], crosspoint[1], 'or')
        ax2.plot([ostart[0], crosspoint[0]], [ostart[1], crosspoint[1]], '-r')
ax2.plot(L_x[0], L_y[0], 'ok')
ax2.plot(L_x[1], L_y[1], 'ok')

for i in np.array([0, 3]):
    projectionStart = (O_x[i], O_y[i])
    result = computeIntersection(linkStart, linkDir, projectionStart, projectionDir)
    targetPoint = projectionStart + projectionDir * result[1]
    ax2.plot([projectionStart[0], targetPoint[0]], [projectionStart[1], targetPoint[1]], '--k')
    ax2.plot(projectionStart[0], projectionStart[1], 'or')
ax2.plot(L_x[0], L_y[0], 'ok')
ax2.plot(L_x[1], L_y[1], 'ok')

ax2.plot([O_x[3], O_x[0]], [O_y[3], O_y[0]], '-r')

linkEnd = np.array([L_x[1], L_y[1]])
ostart = [O_x[0], O_y[0]]
odir = np.array([O_x[1] - O_x[0], O_y[1] - O_y[0]])
odir /= np.linalg.norm(odir)
result = computeIntersection(linkEnd, -projectionDir, ostart, odir)
crosspoint = ostart + odir * result[1]
ax2.plot([linkEnd[0], crosspoint[0]], [linkEnd[1], crosspoint[1]], '--m')
ax2.plot(crosspoint[0], crosspoint[1], 'or')
ax2.plot([crosspoint_tmp[0], crosspoint[0]], [crosspoint_tmp[1], crosspoint[1]], '-r')
ax2.plot([targetpoint_tmp[0], linkEnd[0]], [targetpoint_tmp[1], linkEnd[1]], '-m')

ax2.text(2.0, -3.5, "$S_k$", fontsize=12, color='m')
ax2.text(0.8, -1.3, "$D_{0s}$", fontsize=12, color='m')
ax2.text(2.4, -1.3, "$D_{1s}$", fontsize=12, color='m')
ax2.quiver(4.0, -3.0, 3.0 * math.cos(thetamid), 3.0 * math.sin(thetamid), angles='xy', scale_units='xy', scale=1,
           color='black')
ax2.text(3.6, -1.3, r"$\alpha_k$")
ax2.axis('equal')

for my_ax in [ax, ax2]:
    my_ax.set_xticks([])
    my_ax.set_yticks([])
    my_ax.set_xlabel("")
    my_ax.set_ylabel("")

ax.set_title("Create object segments")
ax2.set_title("Derive link segments")
fig.savefig('samson/doc/source/theory/exposure_models/images/ship-object-exposures/link_object_rays.svg')
plt.close()
