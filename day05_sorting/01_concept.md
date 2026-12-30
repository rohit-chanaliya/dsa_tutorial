# Day 5: Sorting Basics & Custom Comparators — Brute → Better → Optimized

**Striver Alignment:** Step 2.1 (Selection, Bubble, Insertion Sort) & Step 2.2 (Merge Sort, Quick Sort) + Python `sort(key=...)`

---

## 1. Problem Samjho (Bina kisi algorithm ka naam liye)

Tumhare paas ek unsorted array hai:
```python
arr = [64, 25, 12, 22, 11]
```
Goal: isse ascending order mein arrange karna:
```python
[11, 12, 22, 25, 64]
```
**Kyun important hai interviews mein?**
- Binary Search, Two Pointers, Intervals, Greedy — bahut se Medium problems **sorting** pe khade hote hain.
- Startups mein custom ordering (`sort(key=...)`) aur complexity trade-offs (Time vs Space vs Stability) almost har round mein aate hain.

---

## 2. Approach 1: Brute Force — $O(N^2)$ Sorts (Step 2.1)

Sabse natural insaani soch: *"baar-baar smallest element dhundho aur aage rakh do"* (ya *"galat order wale neighbors swap karo"*).

### A. Selection Sort — "Har pass mein minimum select karke aage lao"
```python
def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr
```
**Dry Run on `[64, 25, 12, 22, 11]`:**
| Pass `i` | Unsorted part | `min_idx` (value) | Array after swap |
| :---: | :--- | :---: | :--- |
| 0 | `[64, 25, 12, 22, 11]` | `4` (`11`) | `[11, 25, 12, 22, 64]` |
| 1 | `[25, 12, 22, 64]` | `2` (`12`) | `[11, 12, 25, 22, 64]` |
| 2 | `[25, 22, 64]` | `3` (`22`) | `[11, 12, 22, 25, 64]` |
| 3 | `[25, 64]` | `3` (`25`) | `[11, 12, 22, 25, 64]` |

- **Time:** Best / Avg / Worst sab **$O(N^2)$** (already sorted ho tab bhi poora inner loop chalta hai!).
- **Space:** **$O(1)$** (in-place).
- **Stable?** **No** (swap se equal elements ka original order bigad sakta hai).

### B. Bubble Sort — "Neighbors compare karo, sabse bada end mein push karo"
- Har pass mein `arr[j] > arr[j + 1]` ho toh swap.
- **Optimization:** `swapped = False` flag rakho — agar poore pass mein 0 swaps hon, array sorted hai → `break`!
- **Time:** Best **$O(N)$** *(already sorted with flag)*, Avg/Worst **$O(N^2)$**. **Space:** $O(1)$. **Stable:** Yes.

### C. Insertion Sort — "Playing cards ki tarah har element ko apni sahi jagah insert karo"
- Left side sorted maano; next element uthao aur jab tak left wala bada hai, right shift karo.
- **Time:** Best **$O(N)$** *(almost sorted data pe bahut fast!)*, Avg/Worst **$O(N^2)$**. **Space:** $O(1)$. **Stable:** Yes.

### Scale pe kyun fail hote hain?
- Agar $N = 10^5$, toh $N^2 = \mathbf{10^{10}}$ operations → **TLE!** (100 seconds se zyada!).

---

## 3. Exact Bottleneck Kya Hai?

Saare $O(N^2)$ sorts ek hi galti karte hain:
- Har element ko apni sahi jagah tak pahunchane ke liye **poore array mein linear scan** ya **1-1 step adjacent swaps** karte hain.
- **Sawaal:** *Kya hum problem ko har step pe **aadha (half)** kar sakte hain (Divide & Conquer)?*

Socho:
- $N = 10^5$ ke liye:
  - $N^2 = 10^{10}$ ops (fail)
  - $N \log_2 N \approx 10^5 \times 17 = \mathbf{1.7 \times 10^6}$ ops (**~0.02 sec — ~6000x faster!**)

---

## 4. Approach 2: Optimized — Divide & Conquer ($O(N \log N)$) (Step 2.2)

### A. Merge Sort (Guaranteed $O(N \log N)$, Stable)
1. **Divide:** Array ko beech se 2 halves mein todte jao jab tak size `<= 1` (single element already sorted hota hai!).
2. **Conquer (Merge):** 2 sorted halves ko **Two Pointers (`i`, `j`)** se $O(N)$ mein ek sorted list mein merge karo.

```
         [38, 27, 43, 3]
           /         \
      [38, 27]     [43, 3]
       /    \       /    \
     [38]  [27]   [43]   [3]
       \    /       \    /
      [27, 38]     [3, 43]      <- merge step O(N) per level
           \         /
        [3, 27, 38, 43]         <- total log2(N) levels!
```
- **Total Time:** `log2(N)` levels × `O(N)` merge per level = **$O(N \log N)$** *(Best, Avg, Worst — hamesha guaranteed!)*.
- **Space:** **$O(N)$** extra temp list *(recursion stack $O(\log N)$)*.
- **Stable?** **Yes** *(agar `left[i] <= right[j]` likho — `<=` important hai, `<` nahi!)*.

### B. Quick Sort (In-place Average $O(N \log N)$, Fast Cache)
1. Ek **pivot** element choose karo.
2. **Partition:** pivot se chhote left mein, bade right mein (`O(N)`).
3. Left aur right subarrays par recursively Quick Sort chalao.
- **Time:** Best/Avg **$O(N \log N)$**, Worst **$O(N^2)$** *(agar array already sorted ho aur hamesha last/first element pivot pick karo — randomized pivot se yeh rare ho jaata hai)*.
- **Space:** **$O(\log N)$** recursion stack avg *(in-place, no extra array!)*.
- **Stable?** **No**.

---

## 5. Comparison Table

| Algorithm | Best | Average | Worst | Extra Space | Stable? | Kab Use Hota Hai? |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Selection Sort** | $O(N^2)$ | $O(N^2)$ | $O(N^2)$ | $O(1)$ | No | Minimum swaps chahiye, small N |
| **Bubble Sort** | $O(N)$* | $O(N^2)$ | $O(N^2)$ | $O(1)$ | Yes | Teaching / tiny arrays |
| **Insertion Sort** | $O(N)$ | $O(N^2)$ | $O(N^2)$ | $O(1)$ | Yes | Small / nearly sorted arrays |
| **Merge Sort** | $O(N \log N)$ | $O(N \log N)$ | **$O(N \log N)$** | $O(N)$ | **Yes** | Guaranteed speed, Linked Lists, Stability |
| **Quick Sort** | $O(N \log N)$ | $O(N \log N)$ | $O(N^2)$ | **$O(\log N)$** avg | No | In-place fast sorting (random pivot) |
| **Python `sort()` (Timsort)** | $O(N)$ | $O(N \log N)$ | $O(N \log N)$ | $O(N)$ | **Yes** | Real-world & interview helper (Merge + Insertion hybrid!) |

*(Bubble Sort $O(N)$ best case requires the `swapped` early-exit flag.)*

---

## 6. Interview Weapon: Python Custom Sorting (`sort(key=...)`)

Python ke `sorted(arr, key=...)` / `arr.sort(key=...)` mein **`key`** function batata hai ki comparison kis value ke basis par hoga:

```python
# 1. String ko length ke hisaab se sort karo
words = ["banana", "pie", "apple", "hi"]
words.sort(key=len)  # ['hi', 'pie', 'apple', 'banana']

# 2. Tuple return karo multi-condition sorting ke liye!
#    Sort by frequency DESC (-count), then value ASC (num)
items = [(10, 2), (5, 2), (7, 3)]  # (num, count)
items.sort(key=lambda x: (-x[1], x[0]))
# [(7, 3), (5, 2), (10, 2)]

# 3. Important difference:
#    arr.sort()   -> modifies in-place, returns None!
#    sorted(arr)  -> returns NEW list, original safe!
```

> **Trap:** `arr = arr.sort()` mat likhna — `arr` `None` ban jaayega!

---

## Next Step
1. Practice ([02_practice_questions.py](file:///home/rohit/dsa_tutorial/day05_sorting/02_practice_questions.py)):
   - Q1: `selection_sort(arr)` (Brute $O(N^2)$)
   - Q2: `sort_by_freq_then_val(arr)` (Custom `sort(key=...)` + Day 4 Hashing combo!)
   ```bash
   python3 day05_sorting/02_practice_questions.py
   ```
2. LeetCode ([03_leetcode_912.py](file:///home/rohit/dsa_tutorial/day05_sorting/03_leetcode_912.py)):
   - **LC 912 — Sort an Array** (Merge Sort from scratch — **NO `.sort()` / `sorted()`**!)
   ```bash
   python3 day05_sorting/03_leetcode_912.py
   ```
