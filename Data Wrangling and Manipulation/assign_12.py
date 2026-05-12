# =====================================================
# Assignment 12
# Adult Census Dataset Operations
# =====================================================

# -----------------------------------------
# Import Library
# -----------------------------------------
import pandas as pd

# -----------------------------------------
# Load Dataset
# -----------------------------------------
df = pd.read_csv("adult.csv")

print("Original Dataset:")
print(df.head())

# =====================================================
# s. Create data subsets for Country, Sex, Race
# =====================================================

us_subset = df[df['native-country'] == 'United-States']

male_subset = df[df['sex'] == 'Male']

white_subset = df[df['race'] == 'White']

print("\nUnited States Subset:")
print(us_subset.head())

print("\nMale Subset:")
print(male_subset.head())

print("\nWhite Race Subset:")
print(white_subset.head())

# =====================================================
# t. Merge two subsets
# =====================================================

merged_subset = pd.concat([
    us_subset,
    male_subset
])

print("\nMerged Subsets:")
print(merged_subset.head())

# =====================================================
# u. Sort Data using customer ratings
# (Here we use age because no ratings column exists)
# =====================================================

sorted_data = df.sort_values(
    by='age',
    ascending=False
)

print("\nSorted Data by Age:")
print(sorted_data.head())

# =====================================================
# v. Transposing Data
# =====================================================

transposed_data = df.transpose()

print("\nTransposed Data:")
print(transposed_data.head())

# =====================================================
# w. Melting Data to Long Format
# =====================================================

melted_data = pd.melt(
    df,
    id_vars=['sex'],
    value_vars=['age', 'hours-per-week']
)

print("\nMelted Data:")
print(melted_data.head())

# =====================================================
# x. Casting Data to Wide Format
# =====================================================

pivot_df = df[
    ['sex', 'age']
].head(10)

pivot_df['id'] = [1,2,3,4,5,1,2,3,4,5]

wide_data = pivot_df.pivot(
    index='id',
    columns='sex',
    values='age'
)

print("\nWide Format Data:")
print(wide_data)