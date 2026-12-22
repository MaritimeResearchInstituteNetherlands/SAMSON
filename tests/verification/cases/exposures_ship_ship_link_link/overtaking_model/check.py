import os
import sys
import tomllib

import numpy as np
import pandas as pd
from scipy.stats import norm

with open("main.toml", "rb") as f:
    metadata = tomllib.load(f)

path = metadata["externals"][0]

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), path)))

from utils.gis import haversine

# Workspace and file configuration
ok = True
WORKSPACE_INI = os.getcwd()
OUTPUT_DIR = "Results"
OUTPUT_FILE = "link.csv"

# Ship spacing and velocity constants
B0 = 30  # [m]
B1 = 40  # [m]
V0 = 11  # [m/s]
V1 = 12  # [m/s]
MU0 = -200  # [m]
MU1 = -300  # [m]
SIGMA0 = 100  # [m]
SIGMA1 = 150  # [m]
Q0 = 1000  # [s-1]
Q1 = 2000  # [s-1]
WP0 = [52, 3.5]  # latitude, longitude
WP1 = [52, 4.0]  # latitude, longitude

# Load exposures data
exposures_csv = os.path.join(WORKSPACE_INI, OUTPUT_DIR, OUTPUT_FILE)
df = pd.read_csv(exposures_csv, delimiter=",", skipinitialspace=True)

# Analytical overtaking exposure model
v01 = np.abs(V0 - V1)
b01 = (B0 + B1) / 2.0
mu01 = max(MU0, MU1) - min(MU0, MU1)
sigma01 = np.sqrt(SIGMA0 ** 2 + SIGMA1 ** 2)

term1 = norm.cdf(+b01, loc=mu01, scale=sigma01)
term2 = norm.cdf(-b01, loc=mu01, scale=sigma01)
p_ij = term1 - term2

link_length = haversine(WP0, WP1)

n_rate = link_length * p_ij * Q0 * Q1 * v01 / (V0 * V1)

# Validation array
results = np.zeros(1)

if np.abs(n_rate / df["exposures"].iloc[0] - 1) > 1e-5:
    ok = False
    print("Mismatch of computed overtaking exposure rates.")

if ok:
    print('ok')
