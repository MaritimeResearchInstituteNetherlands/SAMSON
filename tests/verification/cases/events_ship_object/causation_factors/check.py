import os
import sys
import tomllib

import numpy as np
import pandas as pd

with open("main.toml", "rb") as f:
    metadata = tomllib.load(f)

path = metadata["externals"][0]

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), path)))

WORKSPACE = os.getcwd()
case_name = 'case1'
project_name = os.path.basename(WORKSPACE)

case_path = f"{WORKSPACE}/{case_name}"

ok = True
linkobject_exposures = pd.read_csv(f"{case_path}/Results/linkobject.csv").iloc[0]
cellobject_exposures = pd.read_csv(f"{case_path}/Results/cellobject.csv").iloc[0]
causation_factors = pd.read_csv(f"{case_path}/Causation/causationfactors.csv").iloc[0].to_dict()

for collision_type in ['drift', 'ram']:
    for my_df, key in zip([linkobject_exposures, cellobject_exposures], ['link', 'cell']):
        exposure_col = f"{collision_type}Exposure"
        events_col = f"{collision_type}Events"
        if np.abs(my_df[exposure_col] * causation_factors[f"{collision_type}_factor"] - my_df[events_col]) > 1e-7:
            print(f'Causation factor for {collision_type} does not work as expected for {key}s')
            ok = False
if ok:
    print('ok')
