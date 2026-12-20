# 🌙 Nightwatchman AI

Ek chhota sa AI guard jo mere code ki galtiyan khud dhoondhta hai aur Hinglish me samjhata hai.

## Ye karta kya hai

- GitHub pe code push hote hi khud chal padta hai
- SonarCloud se code ke issues laata hai
- Gemini AI har issue ko aasan Hinglish me samjhata hai
- Theek karne ka code bhi deta hai
- Poori report report.md me khud ban jati hai

## Kaise kaam karta hai

1. Main code push karti hoon
2. GitHub Actions Nightwatchman ko chalata hai
3. main.py SonarCloud se issues maangta hai
4. Gemini un issues ko samjhata hai
5. Jawab report.md me save hoke repo me aa jata hai

## Istemaal ki gayi cheezein

- Python
- GitHub Actions
- SonarCloud
- Google Gemini AI

## Report kahan dekhein

Taazi report dekhne ke liye repo me report.md kholo. Har push ke baad ye khud update ho jati hai.

## Note

API keys code me nahi rakhi gayi hain. Laptop pe .env file me aur GitHub pe Secrets me surakshit hain.