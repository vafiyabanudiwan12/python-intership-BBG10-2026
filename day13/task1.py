from bs4 import BeautifulSoup

html_content = """
<div class="profile-card">
    <h2 id="name">Aman Gupta</h2>
    <p class="role">Software Engineer</p>
    <p class="location">Pune, India</p>
</div>
"""

# Parse the HTML
soup = BeautifulSoup(html_content, "html.parser")

# Extract name using ID
name = soup.find(id="name").text

# Extract role using class name
role = soup.find(class_="role").text

# Print the results
print("Name:", name)
print("Role:", role)