import os
import sys
import tomllib
from pathlib import Path

import numpy as np
import pandas as pd

with open("main.toml", "rb") as f:
    metadata = tomllib.load(f)

path = metadata["externals"][0]

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), path)))

from utils.samson import calculate_exposures_cell, get_relative_angle, get_cell_traffic, get_uniform_theta_df

ok = True

WORKSPACE = os.getcwd()
project_name = os.path.basename(WORKSPACE)
main_samson_folder = str(Path(WORKSPACE).parents[0])
case_name = 'casus1'

cell_area = 996744

for case_name in ['specified_heading', 'uniform_heading']:
    case_path = f"{WORKSPACE}/{case_name}"
    cell_exposures = pd.read_csv(f"{case_path}/Results/cell.csv")

    cell_traffic = get_cell_traffic(case_path)
    cell_traffic['key'] = np.arange(cell_traffic.shape[0]) + 1
    cell_traffic['merge_key'] = 0
    cells_combined = cell_traffic.merge(cell_traffic, on=['cell_uid', 'merge_key']).assign(cell_area=cell_area)
    cells_combined = cells_combined[cells_combined.key_x <= cells_combined.key_y].reset_index(drop=True).rename(
        columns={'uid_x': 'trafficA_uid', 'uid_y': 'trafficB_uid'})

    cells_combined['theta'] = get_relative_angle(cells_combined.direction_x, cells_combined.direction_y)
    uniform_theta_df, num_angular_bins = get_uniform_theta_df()

    df1 = cells_combined[cells_combined.theta.isna()].copy().drop(columns=['theta']).merge(uniform_theta_df,
                                                                                           how='cross')
    df2 = cells_combined[cells_combined.theta.notna()].copy()

    df1_calculated = calculate_exposures_cell(df1)
    df2_calculated = calculate_exposures_cell(df2)

    df1_grouped = df1_calculated.groupby(['cell_uid', 'trafficA_uid', 'trafficB_uid'])
    df1_result = (df1_grouped[['exposures', 'events_i', 'events_j']].sum() / num_angular_bins).reset_index()
    df1_result['theta'] = np.nan

    use_cols = df1_result.columns
    cell_exposures_manual = pd.concat([df1_result, df2_calculated[use_cols]])
    cell_exposures_manual = cell_exposures_manual[cell_exposures_manual.exposures > 0]
    merge_cols = ['cell_uid', 'trafficA_uid', 'trafficB_uid']
    check_df = cell_exposures.merge(cell_exposures_manual, on=merge_cols, suffixes=('_cpp', '_manual'),
                                    how='outer').merge(cells_combined[merge_cols])

    if (1 - check_df['exposures_cpp'] / check_df['exposures_manual']).abs().max() > 0.00001:
        ok = False
        print(f'Exposure calculation not correct for case {case_name}')

if ok:
    print("ok")
