import os
from pathlib import Path

import pandas as pd

WORKSPACE = os.getcwd()
project_name = os.path.basename(WORKSPACE)
main_samson_folder = str(Path(WORKSPACE).parents[0])

case_path = f"{WORKSPACE}/casus1_fewobjects"

linkobject_exposures = pd.read_csv(f"{case_path}/Results/linkobject.csv")

ok = True
for use_col in ['ram', 'drift']:
    col_name = f"{use_col}Exposure"
    selection_df = linkobject_exposures[linkobject_exposures[col_name] < 0]
    if selection_df.shape[0] > 0:
        print(f"negative {col_name}!")
        print(selection_df[['objectUID', f'{use_col}Exposure', f'{use_col}Events', f'{use_col}Collisions']])
        ok = False

if ok:
    print('ok')
