import requests

repo = "username/repo"
url = f"https://api.github.com/repos/{repo}/vulnerability-alerts"
headers = {"Accept": "application/vnd.github+json"}

r = requests.get(url, headers=headers)

if r.status_code == 204:
    print("Security alerts enabled")
else:
    print("Security alerts disabled")
