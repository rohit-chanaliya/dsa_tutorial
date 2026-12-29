# Day 4: Hashing (`dict`, `set`, `Counter`) & Frequency Counting

**Striver Alignment:** Step 1.6 (Hashing Theory, Counting Frequencies of Array Elements, Highest/Lowest Frequency Element)

---

## 1. Hashing Kyun Chahiye?

Maan lo `arr = [1, 2, 1, 3, 2, 1]` hai aur interviewer poochta hai: *"har element kitni baar aaya?"*

- **Brute Force:** Har element ke liye pura array dobara loop karo → **$O(N^2)$ time** (slow when $N = 10^5$!).
- **Hashing (Dict / Set):** Ek single pass mein count store kar lo → **$O(N)$ time, $O(N)$ space**!

Hashing ka golden rule: **Space dekar Time bachao.** (Startups & FAANG interviews mein ye sabse common pattern hai!)

---

## 2. Python Ke 3 Main Hashing Tools

### A. `dict` (Key → Value Map) — Frequency Counting
```python
freq = {}
arr = [1, 2, 1, 3, 2, 1]

for x in arr:
    freq[x] = freq.get(x, 0) + 1

print(freq)  # {1: 3, 2: 2, 3: 1}
```
> **Built-in tension mat lo:** `freq.get(x, 0)` ka matlab sirf itna hai — *"agar `x` pehle se `freq` mein hai toh uski value do, warna `0`."*  
> Without `.get()` bhi likh sakte ho:
> ```python
> if x in freq:
>     freq[x] += 1
> else:
>     freq[x] = 1
> ```

### B. `set` (Unique Elements Only) — Fast Lookup
```python
seen = set()
seen.add(10)
print(10 in seen)  # True  -> O(1) average!
print(99 in seen)  # False -> O(1) average!
```
- **When to use:** Duplicates check karna, *"kya ye element pehle dekh chuka hoon?"*

### C. `Counter` (Shortcut — interviews mein tab use karo jab basics clear hon)
```python
from collections import Counter

freq = Counter([1, 2, 1, 3, 2, 1])
print(freq[1])  # 3
print(freq[99]) # 0 (KeyError nahi aata!)
```
> **Practice rule:** `02_practice_questions.py` mein pehle **normal `dict`** se likho taaki logic rock-solid ho!

---

## 3. Dry Run — `count_frequencies([10, 5, 10, 15, 10, 5])`

| Step | `x` | `x in freq`? | `freq` after |
| :---: | :---: | :---: | :--- |
| 1 | `10` | No | `{10: 1}` |
| 2 | `5` | No | `{10: 1, 5: 1}` |
| 3 | `10` | Yes | `{10: 2, 5: 1}` |
| 4 | `15` | No | `{10: 2, 5: 1, 15: 1}` |
| 5 | `10` | Yes | `{10: 3, 5: 1, 15: 1}` |
| 6 | `5` | Yes | `{10: 3, 5: 2, 15: 1}` |

| Operation (`dict` / `set`) | Average Time | Worst Case |
| :--- | :---: | :---: |
| Insert (`d[k] = v` / `s.add(x)`) | $O(1)$ | $O(N)$ (rare hash collision) |
| Lookup (`k in d` / `x in s`) | $O(1)$ | $O(N)$ |
| Delete (`del d[k]` / `s.remove(x)`) | $O(1)$ | $O(N)$ |

---

## 4. Common Beginner Traps
1. **`KeyError`:** `d[k]` se crash ho sakta hai agar `k` dict mein nahi hai — pehle `if k in d:` check karo ya `d.get(k, 0)` use karo.
2. **List ko key mat banao:** `dict` key / `set` element **hashable (immutable)** hona chahiye (`int`, `str`, `tuple` ✅; `list`, `dict` ❌).
3. **Sorting se better?** Strings anagram / duplicate check mein sorting $O(N \log N)$ leti hai; hashing **$O(N)$** leti hai!

---

## Next Step
1. Solve `02_practice_questions.py` using a plain `dict` (**no `Counter`**, no AI autocomplete):
   ```bash
   python3 day04_hashing/02_practice_questions.py
   ```
2. Solve `03_leetcode_242.py` (**LeetCode 242: Valid Anagram**):
   ```bash
   python3 day04_hashing/03_leetcode_242.py
   ```
3. *(Bonus warm-up on LeetCode if you have 10 extra mins)*: **LeetCode 217 — Contains Duplicate** (`set` practice).
