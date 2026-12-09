import pandas as pd
import pyreadstat
import os

# Point to the divorce file 
file_path = os.path.join("md-2024-v1", "md-2024-v1", "md-2024-divorces-v1.dta")

print("Loading divorce data...")
df, meta = pyreadstat.read_dta(file_path, encoding="latin1")
print("Data loaded!")

# We will use the MaleOccupation column as a proxy for education/status
# Note: If there is an actual 'Education' column, we can swap it here.
edu_col = 'MaleOccupation'

# Count divorces by male occupation
print("\nCalculating divorces by male occupation...")
edu_counts = df[edu_col].value_counts().sort_index()

# Create a table
results = []
for code, count in edu_counts.items():
    # We'll just print the codes for now, and you can look them up in the metadata
    results.append({'Occupation Code': code, 'Total Divorces': count})

results_df = pd.DataFrame(results)

print("\n--- Total Divorces by Male Occupation Code (2024) ---")
print(results_df.to_string(index=False))

results_df.to_csv("divorces_by_male_occupation.csv", index=False)
print("\nSuccess! Saved to 'divorces_by_male_occupation.csv'")