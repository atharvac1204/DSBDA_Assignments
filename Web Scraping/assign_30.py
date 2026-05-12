import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
url = "https://books.toscrape.com/"

# Send request
response = requests.get(url)

# Parse HTML
soup = BeautifulSoup(response.text, 'html.parser')

# Find all books
books = soup.find_all(
    'article',
    class_='product_pod'
)

# Empty list
book_data = []

# Loop through books
for book in books:

    title = book.h3.a['title']

    price = book.find(
        'p',
        class_='price_color'
    ).text

    rating = book.p['class'][1]

    book_data.append([
        title,
        price,
        rating
    ])

# Create DataFrame
df = pd.DataFrame(
    book_data,
    columns=[
        'Title',
        'Price',
        'Rating'
    ]
)

# Display output
print(df.head())

# Save CSV
df.to_csv("books.csv", index=False)