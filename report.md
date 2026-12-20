# Nightwatchman Report

Total issues: 2


## Issue
nidhi789-a11y_nightwatchman-ai:sample_bad_code.py line 10: Fix this condition that always evaluates to false. (MAJOR, BUG)

Are yaar, tension mat le! Code me aisi choti-moti galtiyan hoti rehti hain. Chal, ekdum chill hoke samajhte hain ki SonarCloud kya bol raha hai aur ise kaise theek karna hai.

---

### 1. Galti kya hai (What's the issue?)
Bhai, line 10 pe tune ek aisi `if` condition laga di hai jo **zindagi me kabhi true ho hi nahi sakti** (always evaluates to false). Matlab, computer ko pata hai ki yeh condition hamesha galat (False) hi aane wali hai, toh wo andar ka code kabhi chalayega hi nahi.

---

### 2. Kyun buri hai (Why is it bad?)
* **Faltu Code (Dead Code):** Jab wo condition kabhi true hi nahi hogi, toh uske andar ka code kisi kaam ka nahi raha. 
* **Confusion:** Kal ko tu ya koi aur tera dost is code ko padhega, toh sochega ki "Arre, yeh block kyu likha hai?" aur confuse ho jayega.
* **SonarCloud ki daant:** Isiliye SonarCloud isko **MAJOR Bug** bol raha hai kyunki yeh code ki quality kharab kar raha hai.

---

### 3. Theek kaise hogi? (How to fix it?)

Isko theek karne ke liye tujhe check karna padega ki tu actual me kya check karna chahta tha. 

**Maan le tera code kuch aisa tha (Galat wala):**
```python
x = 5

# Yeh condition hamesha false hai kyunki 5 kabhi 10 ke barabar nahi ho sakta
if x == 5 and x == 10:  
    print("Yeh kabhi nahi chalega")
```

**Isko aise theek kar (Sahi wala):**
Tujhe ya toh variable ki value badalni padegi, ya phir condition theek karni padegi taaki wo true ho sake. Jaise yahan agar tu `or` use karega ya sahi value daalega toh baat ban jayegi:

```python
x = 5

# Sahi condition: Ab yeh true ho sakti hai
if x == 5 or x == 10:  
    print("Ab yeh chalega!")
```

**Dusra tareeqa (Agar wo code chahiye hi nahi):**
Agar wo condition kisi matlab ki hi nahi hai, toh poora `if` block hi udaa de bhai! Code jitna saaf hoga, utna badhiya.
