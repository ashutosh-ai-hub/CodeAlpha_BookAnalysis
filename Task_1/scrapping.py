import requests
from bs4 import BeautifulSoup
import pandas as pd

# URL
url = "http://books.toscrape.com/"

# Send request with error handling
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
except requests.exceptions.RequestException as e:
    print(f"Error fetching the website: {e}")
    exit()
soup = BeautifulSoup(response.text, "html.parser")

# Lists to store data
titles = []
prices = []
ratings = []

# Find all books
books = soup.find_all("article", class_="product_pod")

for book in books:
    # Title
    title = book.h3.a["title"]
    titles.append(title)
    
    # Price
    price = book.find("p", class_="price_color").text
    prices.append(price)
    
    # Rating
    rating = book.p["class"][1]
    ratings.append(rating)

# Create DataFrame
df = pd.DataFrame({
    "Title": titles,
    "Price": prices,
    "Rating": ratings
})

# Save to CSV
df.to_csv("books_data.csv", index=False)

print("Data Scraped Successfully!")