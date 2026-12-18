import requests

url = "https://jsonplaceholder.typicode.com/posts"
new_post = {"title": "Different types of greetings", "body": "hi, hello, namaskaram, vanakkam","userId" : 1}

try:
    response = requests.post(url,json=new_post,timeout=10)
    response.raise_for_status()
    print(response.status_code)
    print(response.json())
except requests.exceptions.RequestException as e:
    print(f"Request Failed: {e}")