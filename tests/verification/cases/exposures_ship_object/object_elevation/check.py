import os
import sys
import tomllib

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from matplotlib.lines import Line2D

with open("main.toml", "rb") as f:
    metadata = tomllib.load(f)

path = metadata["externals"][0]

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), path)))

WORKSPACE = os.getcwd()
case_name = 'case1'
project_name = os.path.basename(WORKSPACE)
tol_ratio = 1.01
TOL = 1e-7
ok = True

case_list = ['case1']
objects = pd.concat(
    [pd.read_csv(f"{WORKSPACE}/{case_name}/area/objects.csv", skiprows=1, header=None).assign(case_name=case_name) for
     case_name in case_list]).rename(columns={0: 'objectUID', 8: 'elevation'})
shiptypes = pd.concat(
    [pd.read_csv(f"{WORKSPACE}/{case_name}/traffic/shipcategories.csv").assign(case_name=case_name) for case_name in
     case_list])
linkobject_exposures = pd.concat(
    [pd.read_csv(f"{WORKSPACE}/{case_name}/results/linkobject.csv").assign(case_name=case_name) for case_name in
     case_list])
cellobject_exposures = pd.concat(
    [pd.read_csv(f"{WORKSPACE}/{case_name}/results/cellobject.csv").assign(case_name=case_name) for case_name in
     case_list])

ship_draft = shiptypes.draft.iloc[0]
ship_height = shiptypes.height.iloc[0] - ship_draft

links_merged = linkobject_exposures.merge(objects, on='objectUID', how='right')[
    ['objectUID', 'elevation', 'driftExposure', 'driftCollisions']].fillna(0)
cells_merged = cellobject_exposures.merge(objects, on='objectUID', how='right')[
    ['objectUID', 'elevation', 'driftExposure', 'driftCollisions']].fillna(0)

links_merged['expect_exposure'] = (links_merged.elevation > -ship_draft) & (links_merged.elevation < ship_height)
cells_merged['expect_exposure'] = (cells_merged.elevation > -ship_draft) & (cells_merged.elevation < ship_height)
if ((links_merged['driftExposure'] > 0) != links_merged['expect_exposure']).sum() > 0:
    print('elevation for links does not work')
    ok = False
if ((cells_merged['driftExposure'] > 0) != cells_merged['expect_exposure']).sum() > 0:
    print('elevation for cells does not work')
    ok = False

fig, [ax1, ax2] = plt.subplots(1, 2, figsize=(12, 8), sharex=True,sharey=True)

sns.scatterplot(data=links_merged, x='elevation', y='driftCollisions', color='b', ax=ax1)
sns.lineplot(data=links_merged, x='elevation', y='expect_exposure', color='g', ax=ax1.twinx())
ax1.set_title('Links')

sns.scatterplot(data=cells_merged, x='elevation', y='driftCollisions', color='b', ax=ax2)
sns.lineplot(data=cells_merged, x='elevation', y='expect_exposure', color='g', ax=ax2.twinx())
ax2.set_title('Cells')

fig.legend([Line2D([], [], marker="o", ls="", color="b"), Line2D([], [], color="g"), ],
    ["Drift collisions", "Expect exposure based on draft, height en elevation"], loc="upper center", ncol=2, )

fig.savefig('figure.svg')
plt.close(fig)

if ok:
    print('ok')
