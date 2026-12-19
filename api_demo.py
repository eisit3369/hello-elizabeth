import urllib.request, json
url = "https://api.github.com/users/eisit3369"
with urllib.request.urlopen(url) as response:
    data = json.load(response)
print(data["login"], data["public_repos"])
