import os
import json
import urllib.request
import requests

# --- Fetcher wala hissa ---
PROJECT_KEY = "nidhi789-a11y_nightwatchman-ai"
URL = (
    "https://sonarcloud.io/api/issues/search"
    f"?componentKeys={PROJECT_KEY}&resolved=false"
)

with urllib.request.urlopen(URL) as response:
    data = json.load(response)

issues = data["issues"]
print(f"Total issues: {len(issues)}")
report = [f"# Nightwatchman Report\n\nTotal issues: {len(issues)}\n"]

# --- Explainer wala hissa ---
api_key = os.environ.get("GEMINI_API_KEY")
api_key = api_key.strip()
if not api_key:
    for line in open(".env"):
        if line.startswith("GEMINI_API_KEY="):
            api_key = line.strip().split("=", 1)[1]
# Pehle sirf 2 issue samjhayenge, quota bachane ke liye
for issue in issues[:2]:
    text = f'{issue["component"]} line {issue.get("line")}: {issue["message"]} ({issue["severity"]}, {issue["type"]})'
    print("\n--- ISSUE ---")
    print(text)

    prompt = f"""Tum ek dost jaise coding teacher ho.
Is SonarCloud issue ko aasan Hinglish me samjhao:
{text}

Teen hisso me jawab do:
1. Galti kya hai
2. Kyun buri hai
3. Theek kaise hogi, code ke saath"""

    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"
    jawab = requests.post(
        url,
        headers={"x-goog-api-key": api_key},
        json={"contents": [{"parts": [{"text": prompt}]}]}
    )
    result = jawab.json()
    if "candidates" not in result:
    print("AI ERROR:", result)
    break
    answer = result["candidates"][0]["content"]["parts"][0]["text"]
print(answer)
report.append(f"\n## Issue\n{text}\n\n{answer}\n")

with open("report.md", "w", encoding="utf-8") as f:
    f.write("\n".join(report))
print("\nReport saved in report.md")
