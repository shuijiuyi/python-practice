import urllib.request
import json
url = "https://api.github.com/users/shuijiuyi"
response = urllib.request.urlopen(url)
print(response.status)
data = json.loads(response.read())
print(data["login"])
print(data["public_repos"])
