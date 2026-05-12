# =====================================================
# Assignment 24
# Forest Fires Dataset Operations
# =====================================================

import pandas as pd

# Load Dataset
df = pd.read_csv("forestfires.csv")

print(df.head())

# =====================================================
# a. Create subsets based on area affected
# =====================================================

def classify(area):

    if area == 0:
        return "NotAffected"

    elif area < 50:
        return "PartiallyAffected"

    else:
        return "MostlyAffected"

df['DamageLevel'] = df['area'].apply(classify)

not_affected = df[
    df['DamageLevel'] == 'NotAffected'
]

partial = df[
    df['DamageLevel'] == 'PartiallyAffected'
]

mostly = df[
    df['DamageLevel'] == 'MostlyAffected'
]

print("\nNot Affected:")
print(not_affected.head())

# =====================================================
# b. Merge Two Subsets
# =====================================================

merged_df = pd.concat([
    partial,
    mostly
])

print("\nMerged Dataset:")
print(merged_df.head())

# =====================================================
# c. Sort Data
# =====================================================

sorted_df = df.sort_values(
    by=['temp', 'wind', 'area']
)

print("\nSorted Data:")
print(sorted_df.head())

# =====================================================
# d. Transpose Data
# =====================================================

transposed_df = df.transpose()

print("\nTransposed Data:")
print(transposed_df.head())

# =====================================================
# e. Melt Data
# =====================================================

melted_df = pd.melt(
    df,
    id_vars=['month'],
    value_vars=['temp', 'wind']
)

print("\nMelted Data:")
print(melted_df.head())

# =====================================================
# f. Wide Format
# =====================================================

pivot_df = df[['month', 'temp']].head(10)

pivot_df['id'] = [1,2,3,4,5,1,2,3,4,5]

wide_df = pivot_df.pivot(
    index='id',
    columns='month',
    values='temp'
)

print("\nWide Format:")
print(wide_df)