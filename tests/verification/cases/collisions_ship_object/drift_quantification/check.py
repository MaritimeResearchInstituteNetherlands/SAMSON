import os
import sys
import tomllib

import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

with open("main.toml", "rb") as f:
    metadata = tomllib.load(f)

path = metadata["externals"][0]

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), path)))

from utils.samson import drift_speed, get_allision_probability

WORKSPACE = os.getcwd()
case_name = 'case1'
project_name = os.path.basename(WORKSPACE)

case_path = f"{WORKSPACE}/{case_name}"

tol_ratio = 1.01
ok = True

# assume only one shiptype
platform_gdf = gpd.read_file(f"{case_path}/Export/objects.shp").to_crs(epsg=32631)
shiptypes_df = pd.read_csv(f"{case_path}/Traffic/shipcategories.csv")
link_gdf = gpd.read_file(f"{case_path}/Export/links.shp").to_crs(epsg=32631)
linkobject_exposures = pd.read_csv(f"{case_path}/Results/linkobject.csv")
cellobject_exposures = pd.read_csv(f"{case_path}/Results/cellobject.csv")
platform_gdf['distance'] = platform_gdf.distance(link_gdf.geometry.iloc[0])
causation_factors_df = pd.read_csv(f"{case_path}/Causation/causationfactors.csv")

case_path2 = f"{WORKSPACE}/complicated_wind"
linkobject_exposures2 = pd.read_csv(f"{case_path2}/Results/linkobject.csv")
cellobject_exposures2 = pd.read_csv(f"{case_path2}/Results/cellobject.csv")
results_merged = cellobject_exposures2.merge(linkobject_exposures2, on='objectUID', suffixes=("_cell", "_link")).merge(
    platform_gdf, left_on='objectUID', right_on='uid')
results_merged['ratio'] = results_merged['driftCollisions_link'] / results_merged['driftCollisions_cell']
if (results_merged['driftCollisions_link'] - results_merged['driftCollisions_cell']).abs().max() > 1e-4:
    ok = False
    print("Drift collisions for link and cell deviate too much")

platform_length = 400
shiptype = shiptypes_df.iloc[0]
for col in ['height', 'draft']:
    platform_gdf[col] = shiptype[col]
platform_gdf['drift_factor'] = causation_factors_df['drift_factor'].iloc[0]
platform_gdf['passages'] = 1000
bft_scale = 5
v_wind_ms = drift_speed(bft_scale, platform_gdf.draft, platform_gdf.height)
platform_gdf['manual_p'] = get_allision_probability(platform_gdf.passages, platform_gdf.drift_factor,
                                                    platform_gdf['distance'], v_wind_ms, bft_scale, platform_length,
                                                    anchor_measure=False)

results_df_link = platform_gdf.merge(linkobject_exposures[['objectUID', 'driftCollisions', 'driftExposure']],
                                     left_on='uid', right_on='objectUID')
results_df_link['ratio'] = results_df_link['driftCollisions'] / results_df_link['manual_p']
results_df_cell = platform_gdf.merge(cellobject_exposures[['objectUID', 'driftCollisions', 'driftExposure']],
                                     left_on='uid', right_on='objectUID')

if np.max(np.abs((results_df_link[results_df_link['driftExposure'] > 0].driftExposure / (
        platform_length * 1000)) - 1)) > 0.01:
    print('exposure is not what we expected')
    ok = False

if results_df_link[results_df_link['distance'] < 0].driftCollisions.sum() > 0:
    print("objects to the left should have zero collisions")
    ok = False

avg_ratio = results_df_link[results_df_link['distance'] > 0].ratio.mean()
if avg_ratio > tol_ratio or 1 / avg_ratio > tol_ratio:
    print("drift collisions should not deviate too much from the theoretically expected result")
    ok = False

if results_df_link.driftExposure.std() > 100:
    print("Driftexposure should not deviate too much as a function of the distance between link and object")
    ok = False

if ok:
    print("ok")

# Plotting

fig, [ax, ax2] = plt.subplots(2, 1, figsize=(6, 8), dpi=160)

ax.set_title("Results for one drift direction")
ax.plot(results_df_link["distance"], results_df_link["driftCollisions"], label="SamsonCLI - link")
ax.plot(results_df_cell["distance"], results_df_cell["driftCollisions"], label="SamsonCLI - cell")
ax.plot(results_df_link["distance"], results_df_link["manual_p"], label="Theoretical results")
ax2.set_xlabel("distance")
plot_df = results_merged.head(30)
ax2.set_title('Results for normal windrose')
ax2.plot(plot_df["distance"], plot_df["driftCollisions_link"], label="SamsonCLI - link")
ax2.plot(plot_df["distance"], plot_df["driftCollisions_cell"], label="SamsonCLI - cell")
ax.set_ylabel("Drift collision frequency")  # adjust if needed
ax2.set_ylabel("Drift collision frequency")  # adjust if needed
ax.legend()
ax2.legend()
plt.tight_layout()

fig.savefig("figure1.svg", bbox_inches="tight")
plt.close(fig)
