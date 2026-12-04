# Task 3
import requests

url = "https://httpbin.org/headers"
headers = {"User-Agent": "MyStudyBot/1.0"}

response = requests.get(url, headers=headers)
data = response.json()

print(data)
received_agent = data["headers"]["User-Agent"]
print("Server received User-Agent:", received_agent)

# Proof: this should print MyStudyBot/1.0
assert received_agent == "MyStudyBot/1.0"
print("Proof successful: custom User-Agent was received.")