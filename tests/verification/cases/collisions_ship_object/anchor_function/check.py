import os
import sys
import tomllib

import numpy as np
import pandas as pd

with open("main.toml", "rb") as f:
    metadata = tomllib.load(f)

path = metadata["externals"][0]

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), path)))

from utils.samson import anchor

WORKSPACE = os.getcwd()
case_name = 'case1'
project_name = os.path.basename(WORKSPACE)

case_path = f"{WORKSPACE}/{case_name}"

ok = True

linkobject_exposures = pd.read_csv(f"{case_path}/Results/linkobject.csv").iloc[0]
cellobject_exposures = pd.read_csv(f"{case_path}/Results/cellobject.csv").iloc[0]

if np.abs(linkobject_exposures['driftEvents'] * anchor(7) - linkobject_exposures['driftCollisions']) > 1e-7:
    print('Anchor measure does not work as expected for links')
    ok = False

if np.abs(cellobject_exposures['driftEvents'] * anchor(7) - cellobject_exposures['driftCollisions']) > 1e-7:
    print('Anchor measure does not work as expected for cells')
    ok = False

if ok:
    print('ok')
