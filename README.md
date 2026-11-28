# password_strength_checker
Console password strength checker in Python
# Password Strength Checker

A small Python program that checks how strong a password is. I made it while learning Python and regex for my cybersecurity journey.

## What it does
- Asks for a password (the typing is hidden using `getpass`)
- Checks if the password is too common, like `password` or `123456`
- Gives a score out of 10
- Tells if it is Weak, Medium or Strong
- Gives tips to make the password stronger

## How to run
You only need Python 3. No extra install.

```
python password_strength_checker.py
```

## How the score works

| Check | Points |
|---|---|
| Not a common password | 1 |
| Length 10 or more | 1 |
| Has an uppercase letter | 1 |
| Has uppercase, lowercase, digit and symbol all together | 3 |
| Has a digit | 1 |
| Has a letter | 1 |
| Has a special symbol | 2 |
| **Total** | **10** |

- **8 to 10:** Strong
- **4 to 7:** Medium
- **0 to 3:** Weak

A common password, or a password shorter than 5 characters, is marked weak right away.

## What I practiced
Functions, lists, `if / elif / else`, regular expressions (`re`), the `getpass` module, and testing my own code with different inputs.

## Known limits
- The common password list is short (about 35 words). Real tools use millions.
- A password that contains a common word of 6 or more letters (like `secret`) is marked common, even if it is a long passphrase.
- Accented letters like `é` are counted as special symbols.
- It runs on your computer only. Nothing is saved or sent anywhere. Still, test it with fake passwords, not your real ones.

## How I made it
I wrote the first version myself. I fixed the bugs step by step with hints and code reviews from Claude (an AI assistant), and I tested it with different passwords after each fix.
