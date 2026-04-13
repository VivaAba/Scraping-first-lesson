import requests
from bs4 import BeautifulSoup
import csv
print(requests)

# Step 1:

url = "https://books.toscrape.com"
response = requests.get(url)

# Step 2:

soup = BeautifulSoup(response.text, "html.parser")

# Step 3:

books = soup.find_all("article", class_="product_pod")
print(f"Found {len(books)} books")



# Convert File in Csv:
# Step 4:
with open("books.scv", "w", newline="",encoding="utf-8" ) as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Price", "Avaliability"])

    for book in books:
        # title, price, avalibility:
        title = book.find("h3").find("a")["title"]

        price = book.find("p", class_="price_color").text
        
        availability = book.find("p", class_="instock availability").text.strip()
        
        writer.writerow([title, price, availability])