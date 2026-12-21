import os
import requests

# .env se chabi padho
for line in open(".env"):
    if line.startswith("GEMINI_API_KEY="):
        api_key = line.strip().split("=", 1)[1]

issue = "Remove this unused import of os in sample_bad_code.py line 1"

prompt = f"""Tum ek dost jaise coding teacher ho.
Is SonarCloud issue ko aasan Hinglish me samjhao:
{issue}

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

data = jawab.json()
print (data["candidates"][0]["content"]["parts"][0]["text"])