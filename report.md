# Nightwatchman Report

Total issues: 4


## Issue
nidhi789-a11y_nightwatchman-ai:.github/workflows/nightwatchman.yml line 18: Omitting "--only-binary :all:" can lead to the execution of setup scripts. Make sure it is safe here. (MAJOR, VULNERABILITY)

Arre dost, tension mat le! Ye SonarCloud thoda zyada hi strict ho jata hai, par is baar isne ek asli security vulnerability pakdi hai. Chal, isko ekdum aasan Hinglish me samajhte hain:

---

### 1. Galti kya hai (What's the issue?)
Tere GitHub Actions workflow file (`nightwatchman.yml`) ki line 18 par tu Python ka koi package install kar raha hoga (shayad `pip install` use karke). 

Wahan par tune `--only-binary :all:` flag nahi lagaya hai. Iska matlab hai ki Python sirf pre-compiled package (wheel) download karne ke bajaye, source code bhi download karke uske andar ke `setup.py` script ko run kar sakta hai.

### 2. Kyun buri hai (Why is it bad?)
Agar koi attacker tere project ke dependencies (requirements.txt ya jo bhi tu install kar raha hai) ke sath chhedchhaad kar de, ya koi malicious package download ho jaye, toh jab uska `setup.py` run hoga, wo tere system par ya GitHub runner par kuch bhi unauthorized code execute kar sakta hai. Isse tera secret tokens, code, ya server compromise ho sakta hai. Isiliye SonarCloud bol raha hai ki ye ek **MAJOR VULNERABILITY** hai.

### 3. Theek kaise hogi (How to fix it?)
Iska ilaj bohot simple hai. Jahan bhi tu `pip install` command chala raha hai, wahan aage `--only-binary :all:` jod de. Isse pip sirf binary files hi install karega aur kisi bhi third-party setup script ko chalne nahi dega.

Apne `nightwatchman.yml` me line 18 ko kuch is tarah badal de:

**Pehle jaisa tha (Galt):**
```yaml
- name: Install dependencies
  run: pip install -r requirements.txt
```

**Aise theek karde (Sahi):**
```yaml
- name: Install dependencies
  run: pip install --only-binary :all: -r requirements.txt
```
*(Agar tu kisi specific package ka naam deke install kar raha hai, toh `pip install --only-binary :all: package_name` likh dena).*

Bas itna sa kaam hai, isko commit kar, aur tera ye SonarCloud ka darr khatam! Aur kuch help chahiye ho toh bata, bhai!


## Issue
nidhi789-a11y_nightwatchman-ai:.github/workflows/nightwatchman.yml line 18: Using dependencies without locking resolved versions is security-sensitive. (MAJOR, VULNERABILITY)

Are yaar, kya haal hai? Chinta mat kar, yeh SonarCloud wali cheezain shuru me thodi ajeeb lagti hain par ek baar samajh aa jaye toh halwa hai. 

Tere `nightwatchman.yml` file me line 18 par ek security vulnerability aayi hai. Chal isko apne hi style me teen hisso me tod kar samajhte hain:

---

### 1. Galti kya hai? (What is the issue?)
Dekh, line 18 par tune jo GitHub Action ya dependency use ki hai, usme tune uska exact version lock nahi kiya hai. Matlab tune shayad `v1` ya `latest` likh diya hai, jiska matlab hota hai ki jab bhi workflow chalega, woh uska sabse naya version utha lega. SonarCloud isi baat pe chill raha hai ki bhai, version fix kar, aise hawa me mat chhod.

### 2. Kyun buri hai? (Why is it bad?)
Soch agar woh package/action banane wale ne apna code update kiya aur usme koi galti (bug) ya virus (malicious code) aa gaya, toh tera GitHub Actions workflow bina kisi warning ke woh kharab code download karke chala dega. Tera poora CI/CD pipeline hack ho sakta hai ya build fail ho sakta hai. Isiliye ise **Security Vulnerability** bola gaya hai.

### 3. Theek kaise hogi, code ke saath (How to fix it)
Iska ilaaj bohot simple hai. Bas `v1` ya `main` likhne ki jagah uska exact **SHA hash** ya specific version number (jaise `v1.2.3`) daal de. 

Maan le tera code abhi kuch aisa hai (Galat ❌):
```yaml
- name: Checkout code
  uses: actions/checkout@v4  # Yeh version badalta reh sakta hai
```

Toh isko theek karne ke liye iska **exact version** ya SHA hash use kar (Sahi ✔️):
```yaml
- name: Checkout code
  uses: actions/checkout@v4.1.1 # Ab yeh fix ho gaya, abhi yehi version chalega
```
*(Agar tu SHA hash use karega toh aur bhi zyada secure ho jayega, jaise `actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11` - par version number bhi chal jayega!)*

Isko change karke commit karde, SonarCloud ki yeh shikayat gayab! Aur koi madad chahiye ho toh bata, bhai baitha hai! 😎
