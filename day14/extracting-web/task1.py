from bs4 import BeautifulSoup

html_menu = """
<ul class="nav-links">
    <li><a href="/home">Home</a></li>
    <li><a href="/about">About Us</a></li>
    <li><a href="/contact">Contact</a></li>
</ul>
"""

# Parse the HTML
soup = BeautifulSoup(html_menu, "html.parser")

# Extract and print all link destinations
for link in soup.find_all("a"):
    print(link.get("href"))