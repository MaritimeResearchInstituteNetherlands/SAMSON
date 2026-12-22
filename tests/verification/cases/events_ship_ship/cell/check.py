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
my_list = []

cell_area = 996744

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

df1 = cells_combined[cells_combined.theta.isna()].copy().drop(columns=['theta']).merge(uniform_theta_df, how='cross')
df2 = cells_combined[cells_combined.theta.notna()].copy()

df1_calculated = calculate_exposures_cell(df1)
df2_calculated = calculate_exposures_cell(df2)

df1_grouped = df1_calculated.groupby(['cell_uid', 'trafficA_uid', 'trafficB_uid'])
exposures = df1_grouped[['exposures', 'events_i', 'events_j']].sum() / num_angular_bins

struck_chances = (df1_calculated.assign(p_i_weight=df1_calculated.exposures * df1_calculated.p_i,
                                        p_j_weight=df1_calculated.exposures * df1_calculated.p_j, ).groupby(
    ["cell_uid", "trafficA_uid", "trafficB_uid"]).agg(p_i_weight=("p_i_weight", "sum"),
                                                      p_j_weight=("p_j_weight", "sum"),
                                                      exposures_sum=("exposures", "sum"), ))

struck_chances["p_i"] = (struck_chances["p_i_weight"] / struck_chances["exposures_sum"])
struck_chances["p_j"] = (struck_chances["p_j_weight"] / struck_chances["exposures_sum"])
struck_chances = df1_grouped[['p_i', 'p_j']].mean()

df1_result = exposures.join(struck_chances).reset_index()
df1_result['theta'] = np.nan
use_cols = df1_result.drop(columns=['p_i_weight', 'p_j_weight', 'exposures_sum'], errors='ignore').columns
cell_exposures_manual = pd.concat([df1_result, df2_calculated[use_cols]])

merge_cols = ['cell_uid', 'trafficA_uid', 'trafficB_uid']
check_df = cell_exposures.merge(cell_exposures_manual, on=merge_cols, suffixes=('_cpp', '_manual')).merge(
    cells_combined[merge_cols + ['direction_x', 'direction_y', 'ship_uid_x', 'ship_uid_y', 'ship_ship_factor_x',
                                 'ship_ship_factor_y']])

result_cols = ['exposures', 'events_i', 'events_j']
result_cols_manual = [f"{key}_manual" for key in result_cols]
for use_col in result_cols:
    dev_col = f'{use_col}_dev'
    check_df[dev_col] = ((check_df[f'{use_col}_cpp'] - check_df[f'{use_col}_manual']) / check_df[
        [f'{use_col}_cpp', f'{use_col}_manual']].mean(axis=1)).abs()
    if check_df[dev_col].max() > 0.01:
        print(f"Too large deviation for value {use_col}: {check_df[dev_col].max()}")
        ok = False

if ok:
    print("ok")
