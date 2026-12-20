# Nightwatchman Report

Total issues: 2


## Issue
nidhi789-a11y_nightwatchman-ai:sample_bad_code.py line 10: Fix this condition that always evaluates to false. (MAJOR, BUG)

Are yaar, tension mat le! Code me aisi choti-moti galtiyan hoti rehti hain. Chal, ise ekdum simple Hinglish me samajhte hain ki SonarCloud kya bol raha hai.

---

### 1. Galti kya hai?
Line 10 pe tune ek aisi *condition* (if-else jaisa kuch) laga di hai jo **zindagi me kabhi true ho hi nahi sakti**. Wo hamesha **false** hi rehti hai. Matlab, tu ek aisi diwar todne ki koshish kar raha hai jo wahan hai hi nahi!

### 2. Kyun buri hai?
Bhai, agar koi condition hamesha false hi honi hai, toh uska matlab:
* Uske andar ka code **kabhi execute (run) hi nahi hoga** (wo dead code ban gaya hai).
* Tu apna time waste kar raha hai aisi cheez likh ke.
* Code ko padhte waqt dusra developer (ya tera future self) confuse ho jayega ki yeh line yahan kyun likhi hai.

### 3. Theek kaise hogi, code ke saath?

Maan le tera code kuch aisa dikh raha hai:

**Ganda Code (Jisme galti hai):**
```python
x = 5

# Yeh condition hamesha false hai kyunki 5 kabhi 10 ke barabar nahi ho sakta
if x == 10 and x > 2:  
    print("Yeh kabhi print nahi hoga!")
```

**Sahi Code (Theek karne ke baad):**
Tujhe ya toh wo condition hatani padegi, ya fir check karna padega ki tu exactly kya achieve karna chahta hai. Jaise agar tujhe `x = 5` ke liye hi code chalana hai, toh:

```python
x = 5

# Sahi condition jo true ho sake
if x == 5:  
    print("Yeh bilkul chalega!")
```

**Simple shabdon me bole toh:** Apni `if` ya `while` condition ko ek baar dhyan se dekh, shayad tune koi galat value ya variable compare kar diya hai. Use fix kar de, SonarCloud khush ho jayega! Aur bata, koi aur error ho toh nikaal lenge!
