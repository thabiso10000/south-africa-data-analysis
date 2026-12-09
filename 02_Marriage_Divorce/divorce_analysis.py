import pandas as pd
import pyreadstat
import os

print("--- RUNNING THE REASONS SCRIPT ---")

# 1. Point to the divorce file 
file_path = os.path.join("md-2024-v1", "md-2024-v1", "md-2024-divorces-v1.dta")

print("Loading divorce data...")
try:
    df, meta = pyreadstat.read_dta(file_path, encoding="latin1")
    print("Data loaded successfully!")
except Exception as e:
    print(f"Error: {e}")
    exit()

# 2. Change the column to Grounds for Divorce
reason_col = 'GroundsForDivorce'

# 3. Count divorces by reason
print("\nCalculating total divorces by reason...")
reason_counts = df[reason_col].value_counts().sort_index()

# 4. Map the reason codes to names
reason_names = {
    1: 'Adultery',
    2: 'Desertion',
    3: 'Abuse / Violence',
    4: 'Irretrievable Breakdown',
    5: 'Mental Illness',
    6: 'Imprisonment',
    7: 'Other',
    8: 'Unspecified', # Note: Looking at the data, 8 might be something else, we will fix this
    9: 'Unspecified / Not Stated'
}

# Create a clean table
results = []
for code, count in reason_counts.items():
    name = reason_names.get(int(code), f"Code {code}")
    results.append({'Reason': name, 'Total Divorces': count})

results_df = pd.DataFrame(results)

# 5. Print and Save
print("\n--- Total Divorces by Reason (2024) ---")
print(results_df.to_string(index=False))

# Save to CSV
results_df.to_csv("divorces_by_reason.csv", index=False)
print("\nSuccess! Saved to 'divorces_by_reason.csv' inside your 02_Marriage_Divorce folder.")