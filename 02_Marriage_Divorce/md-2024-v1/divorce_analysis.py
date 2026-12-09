import pandas as pd
import pyreadstat
import os

# 1. Point to the divorce file (note the nested folder structure)
file_path = os.path.join("md-2024-v1", "md-2024-v1", "md-2024-divorces-v1.dta")

print("Loading divorce data...")
try:
    # We still use latin1 encoding just in case Stats SA used special characters
    df, meta = pyreadstat.read_dta(file_path, encoding="latin1")
    print("Data loaded successfully!")
except Exception as e:
    print(f"Error: {e}")
    exit()

# 2. Let's check what the Province column is called. 
# In the marriage/divorce files, it's usually called 'Prov' or 'Province'
# If this fails, it will print the columns for us.
prov_col = 'ProvinceCode' 
if prov_col not in df.columns:
    prov_col = 'Prov' # Try the shorter name

if prov_col not in df.columns:
    print("\nCould not find the Province column. Here are the available columns:")
    print(df.columns.tolist())
    exit()

# 3. Count divorces by province
print("\nCalculating total divorces by province...")

# value_counts() counts how many times each province code appears
divorce_counts = df[prov_col].value_counts().sort_index()

# Map the codes to names
province_names = {
    1: 'Western Cape', 2: 'Eastern Cape', 3: 'Northern Cape', 
    4: 'Free State', 5: 'KwaZulu-Natal', 6: 'North West', 
    7: 'Gauteng', 8: 'Mpumalanga', 9: 'Limpopo', 10: 'Outside RSA'
}

# Create a clean table
results = []
for code, count in divorce_counts.items():
    name = province_names.get(int(code), f"Code {code}")
    results.append({'Province': name, 'Total Divorces': count})

results_df = pd.DataFrame(results)

# 4. Print and Save
print("\n--- Total Divorces by Province (2024) ---")
print(results_df.to_string(index=False))

# Save to CSV
results_df.to_csv("divorces_by_province.csv", index=False)
print("\nSuccess! Saved to 'divorces_by_province.csv' inside your 02_Marriage_Divorce folder.")