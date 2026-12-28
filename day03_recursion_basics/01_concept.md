# Day 3: Recursion Basics (Striver Step 1.5)

**Striver Alignment:** Step 1.5 (Understand Recursion, Base Case, Stack Overflow, Functional Recursion, Fibonacci)

---

## 1. What Is Recursion?

**Recursion** = jab ek function **apne aap ko khud call karta hai**, chhote input ke saath, jab tak ek stopping condition (**base case**) hit na ho jaye.

Socho Russian dolls (doll ke andar chhoti doll):
- Sabse chhoti doll kholne ke baad aur doll nahi hoti → **Base Case** (stop!).
- Har badi doll bas ek step chhoti doll ko call karti hai → **Recursive Case**.

### Har recursive function mein 2 cheezein ZAROORI hain:
1. **Base Case:** Kab rukna hai (`if n == 0: return ...`).
2. **Recursive Case:** Problem ko chhota karke khud ko call karna (`f(n - 1)`).

> **Warning:** Agar base case bhool gaye (ya `n` base case ki taraf nahi badh raha), to function rukega nahi → **Stack Overflow!**  
> Python mein iska error hota hai: `RecursionError: maximum recursion depth exceeded` (default limit ~1000 calls).

---

## 2. Python Syntax You Need Today

```python
def say_hello(n):
    if n == 0:          # Base case (rukne ki condition)
        return
    print("Hello", n)
    say_hello(n - 1)    # Recursive call (chhota input)
```

Notice:
- Function return value nahi bhej raha ho to sirf `return` likh sakte ho (returns `None`).
- Indentation: **4 spaces**!
- Chhota example: `print_n_to_1` aur `print_1_to_n` ka farak dekho — sirf **`print` line ko recursive call se pehle ya baad mein rakhne se** output ulta ho jata hai!

```python
# Prints 3, 2, 1  (print BEFORE recursive call)
def print_n_to_1(n):
    if n == 0:
        return
    print(n)
    print_n_to_1(n - 1)

# Prints 1, 2, 3  (print AFTER recursive call — "backtracking" order!)
def print_1_to_n(n):
    if n == 0:
        return
    print_1_to_n(n - 1)
    print(n)
```

---

## 3. How the Call Stack Works (Dry Run!)

**Dry run: `factorial(3)`**
```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
```

### Going Down (Calls stack mein push hote hain):
1. `factorial(3)` needs `3 * factorial(2)` → pauses & calls `factorial(2)`
2. `factorial(2)` needs `2 * factorial(1)` → pauses & calls `factorial(1)`
3. `factorial(1)` hits **base case** → returns **`1`**!

### Coming Back Up (Stack unwind hota hai):
1. `factorial(2)` receives `1` → returns `2 * 1 = 2`
2. `factorial(3)` receives `2` → returns `3 * 2 = 6` ✅

| Property | Value for `sum_n(n)` / `factorial(n)` |
| :--- | :--- |
| **Time Complexity** | $O(N)$ — function runs `n` times |
| **Space Complexity** | $O(N)$ — call stack mein `n` paused frames stored rehte hain! |

*(Yaad rakhna: Loops mein space $O(1)$ hoti hai, recursion mein call stack ki wajah se $O(N)$ extra space lagti hai!)*

---

## 4. Functional Recursion Pattern

Jab answer **return value** se banate ho (no global variable, no extra counter):
- Break the problem: `f(n) = current_work + f(smaller_n)`
  - Sum of `1..n`: `sum_n(n) = n + sum_n(n - 1)` (base case: `n == 0 → 0`)
  - Factorial `n!`: `factorial(n) = n * factorial(n - 1)` (base case: `n <= 1 → 1`)
  - Fibonacci: `fib(n) = fib(n - 1) + fib(n - 2)` (base cases: `n == 0 → 0`, `n == 1 → 1`)

### Watch Out for Fibonacci Time Complexity!
`fib(4)` calls **both** `fib(3)` and `fib(2)` — isse ek **tree** banta hai aur same values baar-baar calculate hoti hain (`fib(2)` 2 baar, `fib(1)` 3 baar...):
```
        fib(4)
       /      \
    fib(3)   fib(2)
    /    \    /   \
 fib(2) fib(1) fib(1) fib(0)
  /   \
fib(1) fib(0)
```
- Recursive `fib(n)` time complexity: **$O(2^N)$** (slow for big `n` — e.g., `n = 40`!)
- Recursive `fib(n)` space complexity: **$O(N)$** (max call stack depth)
- *(Solve recursive first for LeetCode 509, phir review mein dekhenge ki ise $O(N)$ time, $O(1)$ space kaise banate hain!)*

---

## Next Step
1. Open `02_practice_questions.py`, write both functions **recursively** (no loops, no AI autocomplete!), and run:
   ```bash
   python3 day03_recursion_basics/02_practice_questions.py
   ```
2. Then solve `03_leetcode_509.py` (LeetCode 509: Fibonacci Number) and share your code for review!
