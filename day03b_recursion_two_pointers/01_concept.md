# Day 3.5: Recursion with Two Pointers (Reverse Array & Palindrome)

**Striver Alignment:** Step 1.5 (Reverse an Array, Check if a String is Palindrome — LeetCode 125)

---

## 1. The Two-Pointer Idea (`left` & `right`)

Bahut saare array/string problems mein hum **dono ends se andar ki taraf** aate hain:
- `left` starts at index `0`
- `right` starts at index `len(arr) - 1`
- Har step mein `left` ko `+1` aur `right` ko `-1` karte hain.
- **Base case (kab rukna hai?):** `if left >= right: return`
  - **Even length** (e.g., `4` items): `(0, 3)` → `(1, 2)` → `(2, 1)` → `2 >= 1` → **STOP!**
  - **Odd length** (e.g., `5` items): `(0, 4)` → `(1, 3)` → `(2, 2)` → `2 >= 2` → **STOP!** (middle element ko touch karne ki zaroorat hi nahi!)

---

## 2. Python Syntax You Need Today

### A. Swapping Two List Items (No temp variable!)
```python
arr = [10, 20, 30, 40]
arr[0], arr[3] = arr[3], arr[0]   # -> [40, 20, 30, 10]
```
Python right side ko pehle evaluate karta hai, isliye direct swap bilkul safe hai.

### B. Strings & Character Checks (LeetCode 125 ke liye!)
```python
s = "Madam"
print(s[0])           # 'M'
print(s[0].lower())   # 'm'
print("a".isalnum())  # True  (letter ya digit?)
print("9".isalnum())  # True
print(" ".isalnum())  # False
print(",".isalnum())  # False
```
> **Note:** Lists **mutable** hoti hain (in-place change kar sakte ho), par strings **immutable** hoti hain (character replace nahi kar sakte — sirf read/compare karo).

---

## 3. Dry Runs

### A. Reverse Array In-Place (`arr = [1, 2, 3, 4]`)
```python
def reverse_array(arr, left, right):
    if left >= right:
        return
    arr[left], arr[right] = arr[right], arr[left]
    reverse_array(arr, left + 1, right - 1)
```
| Call | `left >= right`? | Action | `arr` after |
| :--- | :--- | :--- | :--- |
| `(0, 3)` | `0 >= 3` ❌ | swap `arr[0]` & `arr[3]` | `[4, 2, 3, 1]` |
| `(1, 2)` | `1 >= 2` ❌ | swap `arr[1]` & `arr[2]` | `[4, 3, 2, 1]` |
| `(2, 1)` | `2 >= 1` ✅ | **STOP & return!** | `[4, 3, 2, 1]` |

### B. String Palindrome (`s = "madam"`)
- Check ends first: agar `s[left] != s[right]` → **turant `return False`!** (aage check karne ki zaroorat hi nahi!)
- Warna andar ke substring ke liye recurse karo: `return is_palindrome_str(s, left + 1, right - 1)`
- Agar `left >= right` tak sab match ho gaya → **`return True`!**

| Property | Value |
| :--- | :--- |
| **Time Complexity** | $O(N)$ (`N/2` steps) |
| **Space Complexity (Recursion)** | $O(N)$ (call stack frames) |
| **Space Complexity (While loop)** | $O(1)$ (no call stack!) |

---

## 4. Real-World Python Trap (LeetCode 125)

**LeetCode 125** mein `len(s)` **`2 * 10^5` (2 lakh)** tak ho sakta hai!
- Python ki default recursion limit sirf **~1000** hoti hai.
- Agar tum **pure recursion** se LeetCode 125 submit karoge, to bade test case pe **`RecursionError`** aa jayega!
- **Best practice:**
  1. `02_practice_questions.py` mein dono questions **recursion** se likho (pattern lock karne ke liye).
  2. `03_leetcode_125.py` mein **two-pointer `while left < right:` loop** use karo (`O(N)` time, `O(1)` space — LeetCode pe 100% accepted, interview mein bhi best answer!).

---

## Next Step
1. Solve `02_practice_questions.py` using **recursion** (no loops, no `[::-1]`, no `.reverse()`):
   ```bash
   python3 day03b_recursion_two_pointers/02_practice_questions.py
   ```
2. Then solve `03_leetcode_125.py` (LeetCode 125: Valid Palindrome) using **two pointers**:
   ```bash
   python3 day03b_recursion_two_pointers/03_leetcode_125.py
   ```
