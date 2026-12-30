# Day 4: Hashing (`dict`, `set`, `Counter`) — Brute → Better → Optimized

**Striver Alignment:** Step 1.6 (Hashing Theory, Counting Frequencies of Array Elements, Highest/Lowest Frequency Element)

---

## 1. Problem Samjho (Bina Hashing Ke Socho)

Maan lo tumhare paas ek array hai:
```python
arr = [1, 2, 1, 3, 2, 1]
```
Aur tumhe **Q queries** ka answer dena hai — har baar poochha jaata hai: *"number `target` is array mein kitni baar aaya?"*
Queries: `[1, 4, 2, 3]`

Ab bina kisi shortcut ke sochte hain — pehle brute force.

---

## 2. Approach 1: Brute Force (Har Baar Pura Array Scan)

Har query ke liye `arr` ke start se end tak loop chalao aur count karo:
```python
def count_brute(arr, target):
    count = 0
    for x in arr:
        if x == target:
            count += 1
    return count

arr = [1, 2, 1, 3, 2, 1]
for q in [1, 4, 2, 3]:
    print(q, "->", count_brute(arr, q))
```
- **Time:** Ek query = $O(N)$. Agar `Q` queries hain → **$O(Q \times N)$** (agar har element ka freq chahiye to **$O(N^2)$**).
- **Space:** **$O(1)$** (koi extra memory nahi).

**Why it fails at scale (Interview Math):**
- Suppose $N = 10^5$ and $Q = 10^5$.
- Total operations ≈ $10^5 \times 10^5 = \mathbf{10^{10}}$ operations!
- Typical server ~ $10^8$ ops/sec karta hai → **~100 seconds (TLE!)**.

---

## 3. Exact Bottleneck Kya Hai?

Ek cheez notice karo:
- Jab query `1` aayi, humne pura array scan kiya.
- Jab query `2` aayi, **phir se wahi pura array** scan kiya!
- Hum **same data ko baar-baar padh rahe hain**.

**Soch (Optimization Question):**  
*Kya hum array ko sirf **1 baar** padh kar saare answers pehle se save kar sakte hain ("pre-store"), taaki query ke time seedha answer utha lein ("fetch")?*

---

## 4. Approach 2: Better — Array Hashing (Index = Number)

Agar numbers chhote aur non-negative hain (say `0` se `12`), toh ek array `freq` banao jiska **index hi number ho**:
```python
arr = [1, 2, 1, 3, 2, 1]
max_val = max(arr)        # 3
freq = [0] * (max_val + 1)  # [0, 0, 0, 0]

# Pre-store: 1 single pass -> O(N)
for x in arr:
    freq[x] += 1

# freq ab hai: [0, 3, 2, 1]
#  index:       0  1  2  3

# Fetch: O(1)!
for q in [1, 4, 2, 3]:
    print(q, "->", freq[q] if q < len(freq) else 0)
```
- **Time:** Pre-store $O(N)$ + Fetch $O(Q)$ = **$O(N + Q)$**! (vs $10^{10}$, ab sirf $2 \times 10^5$ ops!)
- **Space:** **$O(\text{max\_val})$**.

*(Bonus — lowercase English letters `'a'..'z'` ke liye yeh trick BEST hai! Size sirf `26` hota hai: `freq[ord(ch) - ord('a')] += 1`.)*

**Is Approach Ki Limits (Kahan Toot Jaata Hai?):**
1. **Huge numbers:** Agar `arr = [1, 10**9]`, toh `freq = [0] * (10**9 + 1)` banana padega → ~8 GB RAM (**MLE / crash**), sirf 2 numbers ke liye!
2. **Negative numbers:** `freq[-5]` array mein count nahi karta, Python mein piche se index pakad lega (bug!).
3. **Strings / non-integers:** `"apple"` ko array index nahi bana sakte.

---

## 5. Approach 3: Optimized — Hashing (`dict` / Hash Table)

`dict` (Hash Map) Array Hashing ki saari limits fix karta hai:
- **Huge numbers** (`10**9`)? No problem — sirf wahi keys store hongi jo actually array mein hain!
- **Negative numbers** (`-5`)? No problem!
- **Strings** (`"apple"`)? No problem!

### Andar Kaise Kaam Karta Hai? (Mental Model)
```
key (e.g. "apple" ya 10^9) ──► hash(key) ──► bucket_index = hash_val % table_size ──► store/lookup in O(1)
```
1. **Hash Function:** Har key ko ek integer number (`hash(key)`) mein convert karta hai.
2. **Bucket Index:** Modulo karke internal array mein ek slot (bucket) choose karta hai.
3. **Collision (Interview Bonus):** Kabhi-kabhi 2 different keys same bucket pe land kar sakti hain (jaise `x % 10`: `12` and `22` dono `2` pe).
   - Python `dict` isse **open addressing (probing)** se handle karta hai (Striver mein concept ke taur pe **chaining / linked list** bhi bataya jaata hai).
   - Isliye **Average** time **$O(1)$** hai, aur extreme **Worst Case** (saari keys collide kar jayein) **$O(N)$**.

### Code (Plain `dict` — Step-by-Step)
```python
freq = {}
arr = [1, 2, 1, 3, 2, 1]

# Pre-store: 1 pass -> O(N)
for x in arr:
    if x in freq:
        freq[x] += 1
    else:
        freq[x] = 1
# Short way: freq[x] = freq.get(x, 0) + 1

# Fetch: O(1) average per query!
for q in [1, 4, 2, 3]:
    print(q, "->", freq.get(q, 0))
```

### Dry Run — `count_frequencies([10, 5, 10, 15, 10, 5])`

| Step | `x` | `x in freq`? | `freq` after |
| :---: | :---: | :---: | :--- |
| 1 | `10` | No | `{10: 1}` |
| 2 | `5` | No | `{10: 1, 5: 1}` |
| 3 | `10` | Yes | `{10: 2, 5: 1}` |
| 4 | `15` | No | `{10: 2, 5: 1, 15: 1}` |
| 5 | `10` | Yes | `{10: 3, 5: 1, 15: 1}` |
| 6 | `5` | Yes | `{10: 3, 5: 2, 15: 1}` |

### Python Ke 3 Hashing Tools
- **`dict` (key → value):** Frequency counting, index mapping, grouping.
- **`set` (unique keys only):** Fast existence check (`x in seen`), duplicates detect karna (`O(1)` avg).
- **`Counter` (`collections`):** Ready-made frequency dict (`Counter(arr)`), missing key pe `0` deta hai. *(Practice mein abhi plain `dict` use karo!)*

---

## 6. Comparison Table (Brute → Better → Optimized)

| Approach | Pre-store Time | Each Query | Total (`Q` queries) | Extra Space | Limits |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Brute Force** | $O(1)$ | $O(N)$ | $O(Q \times N)$ | $O(1)$ | Bahut slow ($10^{10}$ ops) |
| **Array Hashing** | $O(N)$ | $O(1)$ | $O(N + Q)$ | $O(\text{max\_val})$ | Negative / huge nums / strings pe fail |
| **`dict` / `set` (Hash Table)** | $O(N)$ | $O(1)$ avg | **$O(N + Q)$ avg** | $O(\text{unique elements}) \le O(N)$ | Worst-case $O(N)$ collision (rare); keys immutable honi chahiye |

| Operation (`dict` / `set`) | Average Time | Worst Case |
| :--- | :---: | :---: |
| Insert (`d[k] = v` / `s.add(x)`) | $O(1)$ | $O(N)$ |
| Lookup (`k in d` / `x in s`) | $O(1)$ | $O(N)$ |
| Delete (`del d[k]` / `s.remove(x)`) | $O(1)$ | $O(N)$ |

---

## 7. Common Beginner & Interview Traps
1. **`KeyError`:** `d[k]` crash karta hai agar `k` dict mein nahi hai — pehle `if k in d:` check karo ya `d.get(k, 0)` use karo.
2. **Unhashable Keys:** `dict` key / `set` element **immutable (hashable)** hona chahiye (`int`, `str`, `tuple` ✅; `list`, `dict` ❌) — kyunki agar key badal gayi toh uska hash badal jaayega aur bucket kho jaayega!
3. **Sorting vs Hashing:** Anagram / duplicate check mein sorting $O(N \log N)$ time leti hai; hashing **$O(N)$** leti hai.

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
