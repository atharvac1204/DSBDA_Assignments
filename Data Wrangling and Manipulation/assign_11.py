# =====================================================
# Assignment 11
# Movie Dataset Operations
# =====================================================

# -----------------------------------------
# Import Library
# -----------------------------------------
import pandas as pd

# -----------------------------------------
# Load Dataset
# -----------------------------------------
df = pd.read_csv("movies.csv")

print("Original Dataset:")
print(df.head())

# =====================================================
# m. Create data subsets for different languages
# =====================================================

english_movies = df[df['original_language'] == 'en']
french_movies = df[df['original_language'] == 'fr']

print("\nEnglish Movies:")
print(english_movies.head())

print("\nFrench Movies:")
print(french_movies.head())

# =====================================================
# n. Merge two subsets
# =====================================================

merged_movies = pd.concat([
    english_movies,
    french_movies
])

print("\nMerged Dataset:")
print(merged_movies.head())

# =====================================================
# o. Sort Data using customer ratings
# =====================================================

sorted_movies = df.sort_values(
    by='vote_average',
    ascending=False
)

print("\nMovies Sorted by Ratings:")
print(sorted_movies.head())

# =====================================================
# p. Transposing Data
# =====================================================

transposed_movies = df.transpose()

print("\nTransposed Data:")
print(transposed_movies.head())

# =====================================================
# q. Melting Data to Long Format
# =====================================================

melted_movies = pd.melt(
    df,
    id_vars=['title'],
    value_vars=['vote_average', 'popularity']
)

print("\nMelted Data:")
print(melted_movies.head())

# =====================================================
# r. Casting Data to Wide Format
# =====================================================

pivot_df = df[
    ['original_language', 'vote_average']
].head(10)

pivot_df['id'] = [1,2,3,4,5,1,2,3,4,5]

wide_movies = pivot_df.pivot(
    index='id',
    columns='original_language',
    values='vote_average'
)

print("\nWide Format Data:")
print(wide_movies)