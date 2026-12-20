# Nightwatchman Report

Total issues: 4


## Issue
nidhi789-a11y_nightwatchman-ai:.github/workflows/nightwatchman.yml line 18: Omitting "--only-binary :all:" can lead to the execution of setup scripts. Make sure it is safe here. (MAJOR, VULNERABILITY)

Arre dost! Pareshan mat ho, security issues dekh kar thoda darr lagta hai shuru me, par ye bilkul aasan hai. Chal, isko ekdum simple Hinglish me samajhte hain.

---

### 1. Galti kya hai? (What's wrong?)
Tere GitHub Actions wale workflow (`nightwatchman.yml`) me line 18 par tu Python ka koi package install kar raha hoga (shayad `pip install`). Wahan tune `--only-binary :all:` lagana bhool gaya hai. 

Jab hum `pip install` karte hain aur ye flag nahi lagate, toh pip kabhi-kabhi source code download karke uske andar ke `setup.py` scripts ko run kar deta hai.

### 2. Ye buri kyun hai? (Why is it bad?)
Ye ek **Vulnerability** hai (Major level ki!). Soch agar tu koi aisa package install kar raha hai jo kisi hacker ne compromise kar liya ho, ya fir koi malicious package ho. Agar tu `--only-binary` use nahi karega, toh wo package apne andar ka code teri machine (ya GitHub runner) par chala dega. Isse tera poora CI/CD pipeline hack ho sakta hai aur secrets leak ho sakte hain.

### 3. Theek kaise hogi? (How to fix it?)
Isse theek karna bohot aasan hai. Tujhe bas apne `pip install` command me `--only-binary :all:` jodna hai, taaki pip sirf pre-compiled binary files download kare, koi custom script run na kare.

**Tera Code (Pehle kaisa tha - Example):**
```yaml
- name: Install dependencies
  run: pip install some-package
```

**Sahi Kiya Hua Code (Ab kaisa hoga):**
```yaml
- name: Install dependencies
  run: pip install --only-binary :all: some-package
```

Bas bhai! Apni `nightwatchman.yml` file me line 18 par ja, jahan bhi `pip install` ho raha hai wahan `--only-binary :all:` add karde. Issue gayab! 🚀 Koi aur dikkat ho toh bata, mil ke solve kar lenge!


## Issue
nidhi789-a11y_nightwatchman-ai:.github/workflows/nightwatchman.yml line 18: Using dependencies without locking resolved versions is security-sensitive. (MAJOR, VULNERABILITY)

Are yaar, tension mat le! SonarCloud thoda strict hota hai, par isko fix karna bilkul halwa hai. Chal, ekdum dost ki tarah tujhe samjhata hoon ki yeh kya chakkar hai aur ise kaise theek karna hai.

---

### 1. Galti kya hai (What is the issue?)
Dekh, tu apne GitHub Actions (`nightwatchman.yml`) wali file me koi tool ya package install kar raha hai, bina uska exact version (lock version) bataye. Matlab tu bol raha hai ki "bhai, jo bhi latest version hai wo utha le". 

### 2. Kyun buri hai (Why is it bad?)
Agar tu version lock nahi karega, toh kal ko agar us package ke banane wale ne usme koi badlav kar diya ya uska server hack ho gaya, toh tera GitHub Action bhi bina kisi warning ke wahi malicious (khatarnak) code run kar dega. Isko **Supply Chain Attack** bolte hain. Security ke taur par yeh ek MAJOR vulnerability hai, isiliye SonarCloud chillara hai.

### 3. Theek kaise hogi, code ke saath (How to fix it with code)

Iska ilaj yeh hai ki tu package ke naam ke baad `@` lagakar uska **exact version number** ya **commit hash** mention kar de. 

**Pehle tera code shayad kuch aisa hoga (Jisme version locked nahi hai):**
```yaml
- name: Run Nightwatchman
  uses: some-action/nightwatchman-action@main   # <-- Yaha 'main' ya 'latest' likha hoga
```

**Isko aise theek karde (Version lock karke):**
```yaml
- name: Run Nightwatchman
  uses: some-action/nightwatchman-action@v1.2.3   # <-- 'main' ki jagah exact version likh de
```
*(Note: `v1.2.3` ki jagah jo bhi latest stable version ho wo daal dena).*

Bas itna sa kaam hai! Ab SonarCloud bhi khush aur tera code bhi secure. Koi aur error aaye toh bata, milke fix kar lenge! 🚀
