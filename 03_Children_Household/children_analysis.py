import pandas as pd
import pyreadstat
import os

# 1. Point to the Person file
file_path = os.path.join("ghs-2025-v1", "ghs-2025-v1", "ghs-2025-person-v1.dta")

print("Loading GHS Person data... (this might take 10 seconds)")
try:
    df, meta = pyreadstat.read_dta(file_path, encoding="latin1")
    print("Data loaded successfully!")
except Exception as e:
    print(f"Error: {e}")
    exit()

# 2. Use the exact column names from the GHS 2025 file
age_col = 'age'
weight_col = 'person_wgt'
# In GHS, 'parthh' usually means "Part of Household". 1 usually means Yes.
moth_col = 'hhc_moth_parthh' 
fath_col = 'hhc_fath_parthh'

# 3. Filter for children (Ages 0 to 17)
print("Filtering for children (0-17 years old)...")
children = df[(df[age_col] >= 0) & (df[age_col] <= 17)].copy()

# 4. Create clear flags (1 = present in household, 0 = not)
# Note: We'll assume 1 means "Yes" for part of household. If it doesn't work, we'll check the codebook.
children['Mother_Present'] = (children[moth_col] == 1)
children['Father_Present'] = (children[fath_col] == 1)

total_children = len(children)
weighted_total = children[weight_col].sum()

# Calculate the weighted numbers
both_parents = children[(children['Mother_Present']) & (children['Father_Present'])][weight_col].sum()
mother_only = children[(children['Mother_Present']) & (~children['Father_Present'])][weight_col].sum()
father_only = children[(~children['Mother_Present']) & (children['Father_Present'])][weight_col].sum()
neither_parent = children[(~children['Mother_Present']) & (~children['Father_Present'])][weight_col].sum()

# 5. Print the results as percentages
print(f"\n--- Living Arrangements of Children (GHS 2025) ---")
print(f"Total sampled children: {total_children:,}")
print(f"Estimated total children in SA: {int(weighted_total):,}\n")

print(f"Both Parents:      {((both_parents / weighted_total) * 100):.1f}%")
print(f"Mother Only:       {((mother_only / weighted_total) * 100):.1f}%")
print(f"Father Only:       {((father_only / weighted_total) * 100):.1f}%")
print(f"Neither Parent:    {((neither_parent / weighted_total) * 100):.1f}%")

# 6. Save results
results_data = {
    'Category': ['Both Parents', 'Mother Only', 'Father Only', 'Neither Parent'],
    'Percentage': [
        round((both_parents / weighted_total) * 100, 1),
        round((mother_only / weighted_total) * 100, 1),
        round((father_only / weighted_total) * 100, 1),
        round((neither_parent / weighted_total) * 100, 1)
    ]
}

results_df = pd.DataFrame(results_data)
results_df.to_csv("children_living_arrangements.csv", index=False)
print("\nSuccess! Saved to 'children_living_arrangements.csv'")