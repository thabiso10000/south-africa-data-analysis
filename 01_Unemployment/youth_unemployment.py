import pandas as pd
import pyreadstat
import os

# Point to the QLFS data file
file_path = os.path.join("qlfs-2026-q3-v1", "qlfs-2026-q3-v1", "qlfs-2026-q3-v1.dta")

print("Loading QLFS data...")
df, meta = pyreadstat.read_dta(file_path, encoding="latin1")
print("Data loaded!")

# Column names we found earlier
age_col = 'Q14AGE'
status_col = 'Status'
weight_col = 'Weight'

# 1. Filter for Youth (Ages 18 to 35)
print("Filtering for youth (18-35)...")
youth_df = df[(df[age_col] >= 18) & (df[age_col] <= 35)].copy()

# 2. Filter for Labour Force (Employed = 1, Unemployed = 2)
youth_labour = youth_df[youth_df[status_col].isin([1, 2])].copy()
youth_labour['is_unemployed'] = (youth_labour[status_col] == 2).astype(int)

# 3. Calculate weighted unemployment for Youth
total_unemployed = youth_labour[youth_labour['is_unemployed'] == 1][weight_col].sum()
total_labour_force = youth_labour[weight_col].sum()

rate = (total_unemployed / total_labour_force) * 100

print(f"\n--- Youth Unemployment Rate (Ages 18-35) ---")
print(f"Youth Unemployment Rate: {rate:.2f}%")