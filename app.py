import requests

r = requests.get("https://api.github.com")
print("GitHub API says:", r.status_code)
