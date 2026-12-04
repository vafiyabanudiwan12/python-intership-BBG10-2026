import urllib.robotparser

# Create a robots.txt parser
rp = urllib.robotparser.RobotFileParser()

# Website robots.txt URL
rp.set_url("https://www.wikipedia.org/robots.txt")

# Read robots.txt file
rp.read()

# Check permission
url = "https://www.wikipedia.org/"
if rp.can_fetch("*", url):
    print("Website allows crawling")
else:
    print("Website does not allow crawling")