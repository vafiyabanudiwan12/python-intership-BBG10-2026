import requests
from bs4 import BeautifulSoup

url = "https://example.com"

response = requests.get(url, timeout=10)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

# Extract title
title = soup.title.get_text(strip=True)

# Extract link URL
link = soup.find("a", href=True)

if link:
    destination = link.get("href")
else:
    destination = "No link found"

# Print output
print("Page Title:", title)
print("Link Destination:", destination)