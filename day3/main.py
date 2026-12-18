import logging
from api_client import fetch_json

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

data = fetch_json("https://api.github.com/users/CodeWithFathima")
if data:
    print("Login:", data["login"])
    print("Public repos:", data["public_repos"])
    print("Followers:", data["followers"])

bad = fetch_json("https://api.github.com/users/this-user-does-not-exist-12345")
print(bad)    