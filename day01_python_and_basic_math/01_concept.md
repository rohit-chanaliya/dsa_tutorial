# Day 1: Python Syntax Reset, Complexity & Digit Extraction

**Striver Alignment:** Step 1.1 (Language Basics), Step 1.2 (Time & Space Complexity), Step 1.4 (Basic Maths — Count Digits)

---

## Part 1: Python Syntax You Need Today

Python uses **4 spaces for indentation** instead of `{}` curly braces, and **no semicolons** `;`.

### 1. Math Operators (Watch out for `/` vs `//`)
```python
a = 17
b = 5

print(a / b)    # 3.4  -> float division (returns decimal)
print(a // b)   # 3    -> integer division (drops decimal — used everywhere in DSA!)
print(a % b)    # 2    -> modulo (remainder)
print(2 ** 3)   # 8    -> power (2^3)
```

### 2. Lists (Dynamic Arrays)
```python
nums = [10, 20, 30]

nums.append(40)     # adds 40 to the end -> [10, 20, 30, 40]   O(1)
nums.pop()          # removes & returns last item -> 40          O(1)
size = len(nums)    # 3
first = nums[0]     # 10 (0-based index)
last = nums[-1]     # 30 (negative index counts from the end!)
```

### 3. Conditionals (`if / elif / else`)
```python
x = 12
if x % 2 == 0:
    print("Even")
elif x < 0:
    print("Negative Odd")
else:
    print("Positive Odd")
```

### 4. Loops (`for` and `while`)
```python
nums = [10, 20, 30]

# Style A: Loop directly over values (use when you DON'T need the index)
for val in nums:
    print(val)

# Style B: Loop over indices 0, 1, 2 (use when you NEED the index)
for i in range(len(nums)):
    print(i, nums[i])

# Style C: while loop (use when you don't know the number of iterations upfront)
n = 1234
while n > 0:
    print(n % 10)
    n = n // 10
```
> **Remember:** `range(5)` produces `0, 1, 2, 3, 4` (it stops **before** `5`).

### 5. Functions
```python
def add(a, b):
    return a + b
```

---

## Part 2: Time & Space Complexity (Striver Step 1.2)

Interviewers don't measure speed in seconds (different laptops have different CPUs). They measure **how the number of steps grows as input size $N$ grows** (Big-O notation).

- **Rule of Thumb:** Online judges do roughly **$10^8$ simple operations per second**.
- Common complexities from fastest to slowest:
  1. **$O(1)$ — Constant:** Direct math or `nums[0]`. Does not depend on $N$.
  2. **$O(\log N)$ — Logarithmic:** Problem shrinks by a factor each step (e.g. `n //= 10` or Binary Search). For $N = 10^9$, takes only ~9–30 steps!
  3. **$O(N)$ — Linear:** One `for` loop through a list of size $N$. Easily handles $N \le 10^6$.
  4. **$O(N^2)$ — Quadratic:** A `for` loop inside a `for` loop. Fails (Time Limit Exceeded) if $N > 10^4$.

**Space Complexity** = extra memory your code creates (not counting the input list itself). Using only a few variables like `count = 0` or `best = nums[0]` is **$O(1)$ extra space**.

---

## Part 3: Digit Extraction Pattern (Striver Step 1.4)

Almost every "digits of a number" problem uses two operations inside a `while` loop:
- `n % 10` → gives the **last digit**
- `n //= 10` (same as `n = n // 10`) → **removes** the last digit

### Dry Run (`n = 1234`):
| Step | `n` before | `n % 10` (last digit) | `n // 10` (remaining) |
| :--- | :--- | :--- | :--- |
| 1 | `1234` | `4` | `123` |
| 2 | `123` | `3` | `12` |
| 3 | `12` | `2` | `1` |
| 4 | `1` | `1` | `0` (loop stops!) |

- **Time Complexity:** $O(\log_{10} N)$ because we divide `n` by `10` at every step.
- **Edge Case to Watch:** What if `n = 0`? The `while n > 0` loop runs `0` times! Always check if `n = 0` needs a special `if n == 0: return 1`.

---

## Next Step
Open `02_practice_questions.py`, write both functions **without AI autocomplete**, and run:
```bash
python3 day01_python_and_basic_math/02_practice_questions.py
```
Then move on to `03_leetcode_1295.py` and share your solutions with me!
