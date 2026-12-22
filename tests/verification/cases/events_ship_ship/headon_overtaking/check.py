import os
import sys
import tomllib

with open("main.toml", "rb") as f:
    metadata = tomllib.load(f)

path = metadata["externals"][0]

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), path)))

from utils.samson import *

# Workspace and file settings
ok = True
case_name = 'case1'
WORKSPACE = os.getcwd()
case_path = f"{WORKSPACE}/{case_name}"
linklink_exposures = pd.read_csv(f'{case_path}/results/linklink.csv')
link_exposures = pd.read_csv(f'{case_path}/results/link.csv')

link_traffic, link_traffic_a, link_traffic_b = get_link_traffic(case_path)

link_merged = link_exposures.merge(link_traffic_a, on='trafficA_uid').merge(link_traffic_b, on='trafficB_uid')
linklink_merged = linklink_exposures.merge(link_traffic_a, on='trafficA_uid').merge(link_traffic_b, on='trafficB_uid')
if ((link_merged['u1'] < link_merged['u2']) != link_merged.struck_chance_i).sum() > 0:
    ok = False
    print('Struck chance not allocated correctly')

if (link_merged.exposures * link_merged.ship_ship_factor_1 - link_merged.events_i).abs().max() > 0.01:
    ok = False
    print("Causation factors for overtaking not correctly applied")

if (linklink_merged.struck_chance_i != 0.5).sum() > 0:
    ok = False
    print("Struck chance for headon should be 0.5")

if (linklink_merged.exposures * linklink_merged.ship_ship_factor_1 / 2 - linklink_merged.events_i).abs().max() > 0.001:
    ok = False
    print('Causation factors for headon not correctly applied')

if ok:
    print('ok')
