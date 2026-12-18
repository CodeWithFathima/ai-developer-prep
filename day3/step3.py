import requests

url = "https://jsonplaceholder.typicode.com/posts/99999"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    print(response.status_code)
    print(response.json())
except requests.exceptions.RequestException as e:
    print(f"Request Failed  : {e}")    