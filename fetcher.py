import json
import urllib.request

PROJECT_KEY = "nidhi789-a11y_nightwatchman-ai"
URL = (
    "https://sonarcloud.io/api/issues/search"
    f"?componentKeys={PROJECT_KEY}&resolved=false"
)

with urllib.request.urlopen(URL) as response:
    data = json.load(response)

issues = data["issues"]
print(f"Total issues: {len(issues)}")

for issue in issues:
    print(issue["component"], "line", issue.get("line"))
    print(" ", issue["message"])
    print(" ", issue["severity"], issue["type"])