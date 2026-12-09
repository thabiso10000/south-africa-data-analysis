import pandas as pd
import pyreadstat
import os

# 1. Point exactly to the .dta file
file_path = os.path.join("qlfs-2026-q3-v1", "qlfs-2026-q3-v1", "qlfs-2026-q3-v1.dta")

print("Loading data... this might take 5-10 seconds.")
try:
    df, meta = pyreadstat.read_dta(file_path, encoding="latin1")
    print("Data loaded successfully!")
except FileNotFoundError:
    print(f"Error: Could not find the file at {file_path}. Check the path!")
    exit()
except Exception as e:
    print(f"An error occurred: {e}")
    exit()

# 2. Set Variables (Standard Stats SA names)
province_col = 'Province'       
status_col = 'Status'       
weight_col = 'Weight'      

# Check if columns exist to prevent a crash
if province_col not in df.columns or status_col not in df.columns:
    print("\nColumn names are different! Look at the list below and update the script:")
    print(df.columns.tolist())
    exit()

# 3. Filter for Labour Force (Employed = 1, Unemployed = 2)
print("Calculating rates...")
df_labour_force = df[df[status_col].isin([1, 2])].copy()
df_labour_force['is_unemployed'] = (df_labour_force[status_col] == 2).astype(int)

# 4. Calculate weighted unemployment by Province
results = []
province_names = {
    1: 'Western Cape', 2: 'Eastern Cape', 3: 'Northern Cape', 
    4: 'Free State', 5: 'KwaZulu-Natal', 6: 'North West', 
    7: 'Gauteng', 8: 'Mpumalanga', 9: 'Limpopo'
}

for prov_code in sorted(df_labour_force[province_col].dropna().unique()):
    prov_data = df_labour_force[df_labour_force[province_col] == prov_code]
    
    # Sum of weights
    total_unemployed = prov_data[prov_data['is_unemployed'] == 1][weight_col].sum()
    total_labour_force = prov_data[weight_col].sum()
    
    if total_labour_force > 0:
        rate = (total_unemployed / total_labour_force) * 100
        results.append({
            'Province': province_names.get(int(prov_code), f"Code {prov_code}"),
            'Unemployment Rate (%)': round(rate, 2)
        })

# 5. Print and Save
results_df = pd.DataFrame(results)
print("\n--- Official Unemployment Rate by Province (Q3 2026) ---")
print(results_df.to_string(index=False))

results_df.to_csv("unemployment_by_province.csv", index=False)
print("\nSuccess! Saved results to 'unemployment_by_province.csv' inside your 01_Unemployment folder.")