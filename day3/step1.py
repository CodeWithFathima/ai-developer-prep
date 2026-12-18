import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts")

print(response.status_code)
data = response.json()
for post in data[:5]:
    print(post["title"])