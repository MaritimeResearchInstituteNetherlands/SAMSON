"""
What do we want to test for ERTV?

This test will require quite some different scripts, because if you want to switch the ertv on/off you need a new case

1 object, 1 cell, platforms spaced at intervals from the traffic objects
1 wind speed
no current
no tide

disable all other measures

iterate over:
environment
- multiple windforce classes

ertv vary:
- location
- time_till_action
- calm_water_speed

Calculate ertv_succes_probability and compare events with collisions:
driftevents* ertv_succes_probability == driftcollisions

"""
import os
import sys
import tomllib

import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

with open("main.toml", "rb") as f:
    metadata = tomllib.load(f)

path = metadata["externals"][0]

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), path)))

from utils.samson import drift_speed, speed_reduction

WORKSPACE = os.getcwd()
case_name = 'case1'
project_name = os.path.basename(WORKSPACE)
tol_ratio = 1.01
TOL = 1e-7
ok = True

for case_name in ['closeby', 'faraway']:
    case_path = f"{WORKSPACE}/{case_name}"

    # assume only one shiptype

    ertv_gdf = gpd.read_file(f"{case_path}/Export/ertvs.shp").to_crs(epsg=32631)  # assume one ERTV
    shiptypes_df = pd.read_csv(f"{case_path}/Traffic/shipcategories.csv")
    link_gdf = gpd.read_file(f"{case_path}/Export/links.shp").to_crs(epsg=32631)
    cells_gdf = gpd.read_file(f"{case_path}/Export/cells.shp").to_crs(epsg=32631)
    linkobject_exposures = pd.read_csv(f"{case_path}/Results/linkobject.csv")
    cellobject_exposures = pd.read_csv(f"{case_path}/Results/cellobject.csv")
    causation_factors_df = pd.read_csv(f"{case_path}/Causation/causationfactors.csv")
    platform_gdf = gpd.read_file(f"{case_path}/Export/objects.shp").to_crs(epsg=32631).merge(
        linkobject_exposures.add_suffix('_link'), left_on='uid', right_on='objectUID_link').merge(
        cellobject_exposures.add_suffix('_cell'), left_on='uid', right_on='objectUID_cell')
    windstrength_df = pd.read_csv(f"{case_path}/Area/windstrength.csv")
    windstrength_df_sel = windstrength_df[windstrength_df.probability == 1]
    if windstrength_df_sel.shape[0] > 1:
        raise Exception("too many wind strenghts!")
    bft_scale = windstrength_df_sel.scale.iloc[0]

    ertvs = pd.read_csv(f"{case_path}/Area/ertvs.csv")
    ertv_operationdata = pd.read_csv(f"{case_path}/Measures/ertvoperationdata.csv")
    ertv_connection_table = pd.read_csv(f"{case_path}/Measures/ertvconnectiontables.csv")

    ertvs_final = ertvs.merge(ertv_operationdata, left_on='operationData_uid', right_on='uid').merge(
        ertv_connection_table, left_on='connection_table_uid', right_on='table_uid')
    ertvs_final['speed'] = ertvs_final['default_speed'].mul(speed_reduction(ertvs_final.scale.values))

    shiptype = shiptypes_df.iloc[0]  # assume one shiptype
    platform_gdf['distance_link'] = platform_gdf.distance(link_gdf.geometry.iloc[0])  # assume one link
    platform_gdf['distance_cell'] = platform_gdf.distance(cells_gdf.centroid.geometry.iloc[0])  # assume one cell

    frequency = 1000
    drift_factor = causation_factors_df.iloc[0].drift_factor
    v_wind_ms = drift_speed(bft_scale, shiptype.draft, shiptype.height)
    platform_gdf['time_from_link'] = platform_gdf['distance_link'] / v_wind_ms
    platform_gdf['time_from_cell'] = platform_gdf['distance_cell'] / v_wind_ms
    platform_gdf_ertv = gpd.sjoin_nearest(platform_gdf, ertv_gdf, distance_col='distance_to_ertv').merge(
        ertvs_final[ertvs_final['scale'] == bft_scale], left_on='uid_right', right_on='uid_x')
    platform_gdf_ertv['ertv_time_to_object'] = platform_gdf_ertv['dispatch_time'] + platform_gdf_ertv[
        'distance_to_ertv'] / platform_gdf_ertv['speed']

    platform_gdf_ertv['ertv_succes_probability_link'] = (platform_gdf_ertv['time_from_link'] > platform_gdf_ertv[
        'ertv_time_to_object']) * platform_gdf_ertv.probability
    platform_gdf_ertv['ertv_succes_probability_cell'] = (platform_gdf_ertv['time_from_cell'] > platform_gdf_ertv[
        'ertv_time_to_object']) * platform_gdf_ertv.probability
    platform_gdf_ertv['ertv_failure_probability_link'] = 1 - platform_gdf_ertv['ertv_succes_probability_link']
    platform_gdf_ertv['ertv_failure_probability_cell'] = 1 - platform_gdf_ertv['ertv_succes_probability_cell']
    platform_gdf_ertv['exposure'] = platform_gdf_ertv.length * frequency
    platform_gdf_ertv['events'] = platform_gdf_ertv.length * frequency * drift_factor
    platform_gdf_ertv['collisions_link'] = platform_gdf_ertv.length * frequency * drift_factor * platform_gdf_ertv[
        'ertv_failure_probability_link']
    platform_gdf_ertv['collisions_cell'] = platform_gdf_ertv.length * frequency * drift_factor * platform_gdf_ertv[
        'ertv_failure_probability_cell']

    use_cols = ['driftExposure', 'driftEvents', 'driftCollisions', 'exposure', 'events', 'collisions']
    platform_gdf_ertv['collision_ratio_link'] = platform_gdf_ertv['driftCollisions_link'] / platform_gdf_ertv[
        'collisions_link']
    platform_gdf_ertv['collision_ratio_cell'] = platform_gdf_ertv['driftCollisions_cell'] / platform_gdf_ertv[
        'collisions_cell']
    if platform_gdf_ertv['collision_ratio_cell'].mean() < 0.99 or platform_gdf_ertv[
        'collision_ratio_cell'].mean() > 1.01:
        print(platform_gdf_ertv[['collisions_cell', 'driftCollisions_cell', 'collision_ratio_cell']])
        ok = False
    if platform_gdf_ertv['collision_ratio_link'].mean() < 0.99 or platform_gdf_ertv[
        'collision_ratio_link'].mean() > 1.01:
        print(platform_gdf_ertv[['collisions_link', 'driftCollisions_link', 'collision_ratio_link']])
        ok = False

    ertv_connect_p = 1 - ertvs_final[ertvs_final['scale'] == bft_scale].probability.iloc[0]

    if (
            linkobject_exposures.driftCollisions.min() / linkobject_exposures.driftCollisions.max() - ertv_connect_p) > 0.01:
        print(linkobject_exposures.driftCollisions.min() / linkobject_exposures.driftCollisions.max(), ertv_connect_p)
        print('final connect p is not right for link')
    if (
            cellobject_exposures.driftCollisions.min() / cellobject_exposures.driftCollisions.max() - ertv_connect_p) > 0.01:
        print(cellobject_exposures.driftCollisions.min() / cellobject_exposures.driftCollisions.max(), ertv_connect_p)
        print('final connect p is not right for cell')

    fig, axs = plt.subplots(1, 2, figsize=(12, 6), sharey=True)
    fig.suptitle(f"case {case_name}")
    for key, ax in zip(['link', 'cell'], axs):
        plot_df = (platform_gdf_ertv.rename(
            columns={f'distance_{key}': 'Distance to object', f'collisions_{key}': 'Manual',
                     f'driftCollisions_{key}': 'SAMSON'}).melt(id_vars=['Distance to object'],
                                                               value_vars=['Manual', 'SAMSON'], var_name='Method',
                                                               value_name='Collision frequency'))

        ax.set_title(f"ERTV effectiveness comparison for {key}s")
        sns.lineplot(data=plot_df, x=f'Distance to object', y='Collision frequency', hue='Method', ax=ax)
    plt.savefig(f'comparison_{case_name}.svg')
    plt.close()

simple_case_names = ['simple_ertv', 'no_ertv', 'all_blacklisted', 'unavailable_scale', 'available_scale', 'high_speed',
                     'two_ertvs', 'two_ertvs_efficient', 'simple_ertv2']
linkobject_exposures = pd.concat(
    [pd.read_csv(f"{WORKSPACE}/{case_name}/results/linkobject.csv").assign(case_name=case_name) for case_name in
     simple_case_names])
cellobject_exposures = pd.concat(
    [pd.read_csv(f"{WORKSPACE}/{case_name}/results/cellobject.csv").assign(case_name=case_name) for case_name in
     simple_case_names])

cell_pivot = cellobject_exposures.pivot(index=['objectUID'], columns=['case_name'], values='driftCollisions')
link_pivot = linkobject_exposures.pivot(index=['objectUID'], columns=['case_name'], values='driftCollisions')

if (link_pivot['all_blacklisted'] - link_pivot['no_ertv']).abs().sum() > TOL:
    print('Blacklisting does not work as expected')
    ok = False
if (link_pivot['unavailable_scale'] - link_pivot['no_ertv']).abs().sum() > TOL:
    print('ertv should not be present due to unavailable scale')
    ok = False
if (link_pivot['available_scale'] - link_pivot['simple_ertv']).abs().sum() > TOL:
    print('ertv should be present due to available scale')
    ok = False
if (link_pivot['simple_ertv'] - link_pivot['no_ertv']).abs().sum() < TOL:
    print('ertv has no effect whatsoever')
    ok = False
if (link_pivot['high_speed'].sort_values(ascending=False).values != link_pivot['high_speed'].values).sum() > 0:
    print('collision frequency does not decrease with distance to object')
    ok = False
if (link_pivot['two_ertvs'] - link_pivot['simple_ertv']).abs().sum() > TOL:
    print('Second ertv should be redundant and have no effect')
    ok = False
if (link_pivot[['simple_ertv', 'simple_ertv2']].min(axis=1) - link_pivot['two_ertvs_efficient']).abs().sum() > TOL:
    print('efficient placed ertvs should work together')
    ok = False

if ok:
    print('ok')
