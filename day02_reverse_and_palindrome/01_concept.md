# Day 2: Reverse a Number, Armstrong & Palindrome Number

**Striver Alignment:** Step 1.4 (Basic Maths — Reverse Number, Check Palindrome, Armstrong Numbers)

---

## 1. Python Tips You Need Today

### Booleans (`True` and `False`)
Notice Python uses **capital `T` and `F`**: `True`, `False`.

Instead of writing:
```python
if rev == original:
    return True
else:
    return False
```
You can write it in **one clean line** (interviewers love this):
```python
return rev == original
```

### Saving the Original Value Before a `while` Loop
When you chop digits with `while n > 0: n //= 10`, **`n` becomes `0` at the end**!  
If you need to compare against the original number later (like in Palindrome or Armstrong), **always save a copy first**:
```python
original = n
while n > 0:
    ...
    n //= 10
# Here n is 0, so compare with `original`, NOT `n`!
```

---

## 2. How to Reverse a Number (`rev = rev * 10 + digit`)

To reverse `123` into `321`, we extract digits from right to left (`3`, then `2`, then `1`) and push them onto `rev`:
- `rev * 10` shifts all existing digits one place to the left.
- `+ digit` puts the new digit in the ones place.

### Dry Run (`n = 123`, `rev = 0`):
| Step | `n` before | `digit = n % 10` | `rev = rev * 10 + digit` | `n = n // 10` |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `123` | `3` | `0 * 10 + 3 = 3` | `12` |
| 2 | `12` | `2` | `3 * 10 + 2 = 32` | `1` |
| 3 | `1` | `1` | `32 * 10 + 1 = 321` | `0` (stop!) |

- **What happens with trailing zeros like `n = 1200`?**  
  First `0`: `0 * 10 + 0 = 0`. Second `0`: `0 * 10 + 0 = 0`. Then `2` -> `2`, `1` -> `21`. So `1200` reverses to `21`.
- **Complexity:** $O(\log_{10} N)$ time, $O(1)$ extra space.

---

## 3. Armstrong Number (Striver Step 1.4)

A number with $k$ digits is an **Armstrong number** if the sum of `(each digit) ** k` equals the original number.
- `153` has `3` digits: $1^3 + 5^3 + 3^3 = 1 + 125 + 27 = 153$ → `True`
- `1634` has `4` digits: $1^4 + 6^4 + 3^4 + 4^4 = 1 + 1296 + 81 + 256 = 1634$ → `True`
- `123` has `3` digits: $1^3 + 2^3 + 3^3 = 36 \ne 123$ → `False`

Notice how this combines **Day 1** (count digits `k`) + **Day 2** (extract digits & `digit ** k`)!

---

## 4. Palindrome Number Edge Cases (LeetCode 9)

A palindrome reads the same forward and backward (`121` → `True`).  
**Two classic traps to handle upfront:**
1. **Negative numbers** (e.g. `-121`): reversed with sign it's `121-`, which is **never** a palindrome → immediately `return False` if `x < 0`!
2. **`0`**: `0` reversed is `0` → `True`.

*(Bonus startup-interview follow-up: Can we reverse only **half** the digits to avoid integer overflow in languages like C++/Java? We'll discuss that after you solve the standard version!)*

---

## Next Step
Open `02_practice_questions.py`, write both functions **without AI autocomplete**, and run:
```bash
python3 day02_reverse_and_palindrome/02_practice_questions.py
```
Then solve `03_leetcode_9.py`!
