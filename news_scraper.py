import requests
from bs4 import BeautifulSoup

# Website to scrape
url = "https://www.bbc.com/news"

# Fetch HTML
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Extract headlines
headlines = soup.find_all("h2")

# Save to text file
with open("headlines.txt", "w", encoding="utf-8") as file:
    for h in headlines:
        title = h.get_text(strip=True)
        if title:
            file.write(title + "\n")

print("Headlines scraped and saved to headlines.txt")
