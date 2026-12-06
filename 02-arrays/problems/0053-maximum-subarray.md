# 53. Maximum Subarray

| | |
|---|---|
| **Link** | [leetcode.com/problems/maximum-subarray](https://leetcode.com/problems/maximum-subarray/) |
| **Difficulty** | Medium |
| **Pattern** | Kadane's algorithm (DP with O(1) space) |
| **Stage** | Arrays · Level 2: Core Patterns |
| **Solved** | 12 Nov 2026 · Solved alone |

---

## ⚡ Quick Revision Card (read this first when revising)

- **Question:** largest sum of any **contiguous**, non-empty subarray.
- **Core idea:** at each element, either **extend** the running subarray or **start fresh** here.
- **Rule:** `current = max(x, current + x)` → drop the running sum when it is negative.
- **Answer:** `best = max(best, current)` after every step.
- **Init:** both `current` and `best` = `arr[0]` (never 0, or all-negative arrays break).
- **Complexity:** O(n) time, O(1) space.
- **Memory trick:** *"If the past is negative, let it go."*

---

## Problem

Given an integer array `nums`, find the **contiguous subarray** (at least one element) with the largest sum, and return that sum.

```
Input:  nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
Output: 6            # subarray [4, -1, 2, 1]

Input:  nums = [1]                 Output: 1
Input:  nums = [5, 4, -1, 7, 8]    Output: 23   # whole array
```

**Constraints:** `1 <= n <= 10^5`, `-10^4 <= nums[i] <= 10^4`
→ n up to 10⁵ means O(n²) is too slow (10¹⁰ operations). We need **O(n)** or **O(n log n)**.

**Words that matter:**
- *Contiguous*: the elements must sit next to each other. You can't skip any (that would be a subsequence).
- *At least one element*: an empty subarray (sum 0) is **not** allowed, so the answer can be negative.

---

## 1. Brute Force

**Idea:** generate every subarray `[i..j]`, compute its sum, keep the maximum.

### Version A: three loops, O(n³)
Re-sum every subarray from scratch.
```python
def max_subarray_brute_n3(arr):
    n = len(arr)
    best = arr[0]
    for i in range(n):
        for j in range(i, n):
            s = 0
            for k in range(i, j + 1):
                s += arr[k]
            best = max(best, s)
    return best
```

### Version B: two loops, O(n²)
The sum of `[i..j]` is just the sum of `[i..j-1]` plus `arr[j]`, so keep a running sum.
```python
def max_subarray_brute_n2(arr):
    n = len(arr)
    best = arr[0]
    for i in range(n):
        s = 0
        for j in range(i, n):
            s += arr[j]          # reuse the previous sum
            best = max(best, s)
    return best
```

**Where's the waste?** For every new start `i` we rebuild sums we've already seen. And when a prefix of the subarray has a negative sum, we keep carrying it, even though dropping it would always give a bigger sum.

---

## 2. Optimal Approach: Kadane's Algorithm

Scan left to right once. At index `i`, ask:

> *What is the best sum of a subarray that **ends exactly at i**?*

There are only two choices:
1. **Extend** the best subarray ending at `i-1`: `current + arr[i]`
2. **Start fresh** at `i`: `arr[i]`

Pick the bigger one. The answer is the largest of these "best ending here" values over all `i`.

**DP view:**
```
dp[i] = max(arr[i], dp[i-1] + arr[i])
answer = max(dp[0..n-1])
```
Each `dp[i]` uses only `dp[i-1]`, so the array becomes one variable, `current`. That's how Kadane gets O(1) space.

---

## 3. Algorithm

1. Set `current = arr[0]` and `best = arr[0]`.
2. For `i` from 1 to n-1:
   - `current = max(arr[i], current + arr[i])` (extend or start fresh)
   - `best = max(best, current)` (record a new best)
3. Return `best`.

---

## 4. My Final Approach (code)

```python
def maxSubArray(nums):
    current = best = nums[0]          # a single element is a valid subarray
    for x in nums[1:]:
        current = max(x, current + x) # extend, or start fresh if the past is negative
        best = max(best, current)
    return best
```

**How I explained it (my own words, corrected):**
Start with the first value as both the running sum and the overall max, because a single element is also a subarray. From index 1, check whether `currentSum + value` is bigger than `value` alone. If it is, keep extending the subarray. If not, start a new subarray from this value. After each step, compare the running sum with the overall max and keep the bigger one. Return the overall max at the end.

---

## 5. Dry Run

`nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]`

| i | x | current + x | Decision | current | best |
|---|---|---|---|---|---|
| 0 | -2 | n/a | init | -2 | -2 |
| 1 | 1 | -1 | start fresh (1 > -1) | 1 | 1 |
| 2 | -3 | -2 | extend (-2 > -3) | -2 | 1 |
| 3 | 4 | 2 | start fresh (4 > 2) | 4 | 4 |
| 4 | -1 | 3 | extend | 3 | 4 |
| 5 | 2 | 5 | extend | 5 | 5 |
| 6 | 1 | 6 | extend | 6 | **6** |
| 7 | -5 | 1 | extend | 1 | 6 |
| 8 | 4 | 5 | extend | 5 | 6 |

**Answer: 6**, from subarray `[4, -1, 2, 1]` (indices 3 to 6).

**Visual: the running sum (`current`) over time**
```
 i:        0    1    2    3    4    5    6    7    8
 x:       -2    1   -3    4   -1    2    1   -5    4
 current: -2    1   -2    4    3    5    6    1    5
                     ▲    ▲                ▲
            negative ┘    └ dropped it,    └ peak = 6 (best)
            → drop next     start fresh
```

---

## 6. Why Does This Work?

- Every subarray ends **somewhere**. If we know the best subarray ending at each index, the overall best is the largest of those.
- Suppose the best subarray ending at `i-1` has a **negative** sum. Adding it to anything in front of `arr[i]` makes that sum **smaller**. So the best subarray ending at `i` should drop it and start at `i`.
- If that sum is **zero or positive**, keeping it never hurts, so we extend.
- `current + x > x` is the same test as `current > 0`. The whole algorithm comes down to one rule: **carry the running sum only while it's non-negative.**
- `best` is updated at every index, so the peak is never lost, even if `current` drops later.

---

## 7. Complexity Analysis

| Approach | Time | Auxiliary space | Notes |
|---|---|---|---|
| Brute force (3 loops) | O(n³) | O(1) | re-sums every subarray |
| Brute force (2 loops) | O(n²) | O(1) | running sum per start index |
| Divide and conquer | O(n log n) | O(log n) | recursion stack (see follow-up 6) |
| **Kadane** | **O(n)** | **O(1)** | one pass, two variables |

---

## 8. Important Interview Explanation (say this in about 60 seconds)

> "The brute force checks every subarray. That's O(n²) with a running sum, which is too slow for n = 10⁵.
> For each index, I track the best sum of a subarray **ending at that index**. There are only two options: extend the previous subarray or start a new one here. If the running sum so far is negative, it can only reduce whatever comes next, so I drop it and start fresh. Otherwise I extend.
> I keep a global maximum of these values. I initialise both to the first element, not zero, so an all-negative array returns its largest element.
> It's one pass, so O(n) time, with O(1) extra space. It's dynamic programming where I only keep the previous state."

---

## 9. Edge Cases

| Case | Example | Expected | Why it matters |
|---|---|---|---|
| Single element | `[7]` / `[-7]` | 7 / -7 | loop runs 0 times; init must already be correct |
| **All negative** | `[-3, -1, -2]` | **-1** | breaks if `best` starts at 0 |
| All positive | `[5, 4, 7]` | 16 | answer is the whole array |
| Zeros | `[0, -1, 0]` | 0 | a sum of 0 is valid; never start from -1 |
| Peak in the middle | `[-2, 1, -3, 4, -1, 2, 1, -5, 4]` | 6 | `best` must keep the old peak |
| Ties | `[1, -1, 1]` | 1 | sum is the same; matters only if indices are asked for |
| Large input | n = 10⁵ | n/a | O(n²) times out |

---

## 10. Common Mistakes / Traps

1. **Starting `best` (or `current`) at 0**, which returns 0 for `[-3, -1, -2]` when the answer is -1.
2. **Resetting to 0 instead of to `x`.** `current = max(0, current + x)` is a different problem: it allows an empty subarray.
3. **Updating `best` only when you start fresh**, instead of after *every* step.
4. **Mixing up subarray and subsequence.** With a subsequence you could just add all the positive numbers.
5. **Returning `current` instead of `best`.** `current` is the best sum *ending at the last index*, not overall.
6. **Integer overflow** in Java/C++ on bigger constraints. Use `long`. (It's fine here: 10⁵ × 10⁴ = 10⁹ < 2³¹.)

---

## 11. What I Missed Initially

- I set the running value to `arr[0]` but **didn't mention initialising `overallMax` to `arr[0]`**. That's needed for all-negative arrays.
- I called the running value `currentMax`. **`currentSum` is clearer**: it's the best sum *ending here*, not a maximum of anything yet.
- I **didn't state the complexity**. Always say time *and* space.
- I described the brute force as "all subarrays", but **didn't say it can be O(n²)** with a running sum instead of O(n³).
- In the indices follow-up, I wrote the subarray as `[1]` when it was **`[-1]`**. Write the actual value from the array, not the index.
- Tie-break follow-up:
  - `>=` means "keep the **latest**", not "keep the **longest**".
  - My first condition used `and` instead of `or`, and compared lengths the wrong way round. It would return **-2 for `[-2, 5]`**.
  - **Lesson:** trace a condition on a 2 to 3 element input before trusting it.

---

## 12. Recognition Trigger ⭐

Think **Kadane** when you see:
- "**contiguous subarray**" + "**maximum (or minimum) sum**"
- "best/largest/most profitable **consecutive** stretch"
- n up to 10⁵ with subarray sums, so an O(n) single pass is expected
- a variant: "max product subarray", "circular array", "max absolute sum", "max profit from one buy and one sell"

Not Kadane when:
- **Count** subarrays with sum = K → prefix sum + HashMap (LC 560)
- **Fixed** window size k → sliding window (LC 643)
- Longest subarray with sum ≤ K and all positive numbers → sliding window (LC 209)

---

## 13. Related Concepts / Patterns

| Problem | Link to this one |
|---|---|
| [121. Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Kadane on day-to-day price differences, or "running minimum" |
| [152. Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | Kadane, but track both max **and** min (negatives flip) |
| [918. Maximum Sum Circular Subarray](https://leetcode.com/problems/maximum-sum-circular-subarray/) | max(Kadane, total − min-Kadane) |
| [1749. Maximum Absolute Sum of Any Subarray](https://leetcode.com/problems/maximum-absolute-sum-of-any-subarray/) | max(Kadane-max, \|Kadane-min\|) |
| [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | same "subarray sum" world, but counting → prefix sums |

**Concepts:** dynamic programming (state = best ending at i), greedy local choice, prefix sums (see follow-up 7).

---

## 14. One-Line Memory Trick 🧠

> **"If the past is negative, let it go."**
> `current = max(x, current + x)`; `best = max(best, current)`

---

## 15. Interview Follow-Up Questions (with answers)

### Follow-up 1: Return the subarray itself (start and end indices), not just the sum
**Key idea:** keep **three** markers.

| Variable | Meaning |
|---|---|
| `temp_start` | where the **current** running subarray began |
| `start`, `end` | where the **best** subarray found so far begins and ends |

- When you **start fresh** at `i`, set `temp_start = i`.
- When you find a **new best**, set `start = temp_start` and `end = i`.

```python
def max_subarray_with_indices(arr):
    current = best = arr[0]
    start = end = temp_start = 0
    for i in range(1, len(arr)):
        if arr[i] > current + arr[i]:     # running sum is negative → start fresh
            current = arr[i]
            temp_start = i
        else:
            current += arr[i]
        if current > best:                # new best → save its boundaries
            best = current
            start, end = temp_start, i
    return best, start, end, arr[start:end + 1]
```

| i | x | Action | current | temp_start | best | start, end |
|---|---|---|---|---|---|---|
| 0 | -2 | init | -2 | 0 | -2 | 0, 0 |
| 1 | 1 | fresh | 1 | **1** | 1 | **1, 1** |
| 2 | -3 | extend | -2 | 1 | 1 | 1, 1 |
| 3 | 4 | fresh | 4 | **3** | 4 | **3, 3** |
| 4 | -1 | extend | 3 | 3 | 4 | 3, 3 |
| 5 | 2 | extend | 5 | 3 | 5 | **3, 5** |
| 6 | 1 | extend | 6 | 3 | 6 | **3, 6** |
| 7 | -5 | extend | 1 | 3 | 6 | 3, 6 |
| 8 | 4 | extend | 5 | 3 | 6 | 3, 6 |

Result: `(6, 3, 6, [4, -1, 2, 1])`

**Why `temp_start` is separate:** a fresh start isn't always a new best. `start` should move only when the new subarray actually beats the saved one.

**Check: all negative `[-3, -1, -2]`** → `(-1, 1, 1, [-1])`. It starts fresh at i=1, and -1 beats -3, so the boundaries are saved.

---

### Follow-up 2: Two subarrays tie for the best sum. Which one is returned? How do you return the longest?

| Condition | Returns on a tie |
|---|---|
| `if current > best` | the **first** one found |
| `if current >= best` | the **latest** one found (not the longest) |
| below | the **longest** one |

`[1, -1, 1]` with `>` returns `(1, 0, 0, [1])`. The tie at i=2 (subarray `[1, -1, 1]`) is ignored.

**Why `>=` is not "longest":** on `[1, -1, 1, -5, 1]`, `>=` first saves `0..2` (length 3), then overwrites it at i=4 with `4..4` (length 1).

**Correct tie-break for longest:**
```python
cur_len   = i - temp_start + 1
saved_len = end - start + 1
if current > best or (current == best and cur_len > saved_len):
    best = current
    start, end = temp_start, i
```
- `or`: a strictly bigger sum must **always** win, whatever its length.
- `cur_len > saved_len`: on a tie, replace only when the **current** one is longer.

> ❌ My first attempt: `if current >= best and saved_len > cur_len:`
> On `[-2, 5]` it never saves 5 (lengths 1 and 1), so it returns -2.

---

### Follow-up 3: What if an empty subarray is allowed (answer at least 0)?
Start from 0 and reset to 0:
```python
current = best = 0
for x in arr:
    current = max(0, current + x)
    best = max(best, current)
```
`[-3, -1, -2]` → 0. (This is the "classic textbook" Kadane. Don't use it for LC 53.)

---

### Follow-up 4: Maximum **product** subarray (LC 152)
A negative times a negative becomes positive, so the **smallest** product so far can become the largest. Track both.
```python
def maxProduct(nums):
    cur_max = cur_min = best = nums[0]
    for x in nums[1:]:
        if x < 0:
            cur_max, cur_min = cur_min, cur_max   # a negative flips max and min
        cur_max = max(x, cur_max * x)
        cur_min = min(x, cur_min * x)
        best = max(best, cur_max)
    return best
```
`[2, 3, -2, 4]` → 6 · `[-2, 3, -4]` → 24

---

### Follow-up 5: The array is **circular** (LC 918)
The best subarray either doesn't wrap (normal Kadane), or it does. A wrapping subarray is **everything except a middle part**, so remove the **minimum** subarray.
```
[ 5, -3, 5 ]   circular
  ─┐      ┌─      wrapping answer = total − (minimum subarray)
   └ -3 ──┘                       = 7 − (−3) = 10   → [5, 5]
```
```python
def maxSubarraySumCircular(nums):
    cur_max = best_max = cur_min = best_min = nums[0]
    total = nums[0]
    for x in nums[1:]:
        cur_max = max(x, cur_max + x); best_max = max(best_max, cur_max)
        cur_min = min(x, cur_min + x); best_min = min(best_min, cur_min)
        total += x
    if best_max < 0:          # all negative: total − min would be the empty subarray
        return best_max
    return max(best_max, total - best_min)
```

---

### Follow-up 6: Solve it with divide and conquer, O(n log n)
LeetCode itself asks for this as a follow-up. Split at the middle. The best subarray is either in the **left half**, in the **right half**, or **crosses the middle**.
```
[ -2  1  -3  4 | -1  2  1  -5  4 ]
   left half   |   right half
        ◄──── crossing: best suffix of left + best prefix of right
```
```python
def maxSubArray_dc(nums):
    def solve(l, r):
        if l == r:
            return nums[l]
        m = (l + r) // 2
        left_best, right_best = solve(l, m), solve(m + 1, r)
        s, cross_left = 0, float('-inf')
        for i in range(m, l - 1, -1):            # best sum ending at m, going left
            s += nums[i]; cross_left = max(cross_left, s)
        s, cross_right = 0, float('-inf')
        for i in range(m + 1, r + 1):            # best sum starting at m+1, going right
            s += nums[i]; cross_right = max(cross_right, s)
        return max(left_best, right_best, cross_left + cross_right)
    return solve(0, len(nums) - 1)
```
T(n) = 2T(n/2) + O(n) → **O(n log n)** time, **O(log n)** stack. It's slower than Kadane, but it's the basis of segment-tree range queries.

---

### Follow-up 7: Explain it with prefix sums
The sum of `[i..j]` = `prefix[j+1] − prefix[i]`. To maximise it for each `j`, subtract the **smallest prefix seen before it**. That's the same idea as Best Time to Buy and Sell Stock.
```python
def maxSubArray_prefix(nums):
    prefix, min_prefix, best = 0, 0, float('-inf')
    for x in nums:
        prefix += x
        best = max(best, prefix - min_prefix)   # best subarray ending here
        min_prefix = min(min_prefix, prefix)    # update AFTER (non-empty subarray)
    return best
```

---

### Follow-up 8: Maximum sum **rectangle** in a 2D matrix
Fix a top row and a bottom row. Collapse the rows between them into one array of column sums, then run Kadane on it.
```
rows top..bottom  →  col sums [c0, c1, c2, …]  →  Kadane
```
Time **O(rows² × cols)**.

---

## 🧪 Self-Test (answer from memory before re-reading)

1. Why must `best` start at `arr[0]` and not 0? Give an input that breaks the 0 version.
2. `current + x > x` is the same test as which simpler condition?
3. What does `current` represent at index i? (Exact words.)
4. Return the indices: which three variables do you need, and when does each one change?
5. What changes for the product version, and why?
6. Circular version: what's the special case, and why?

---

## 🔁 Revision Log

Re-solve from a **blank editor**, without looking at this file first.

| Revision | Due | Done | Time | Result (solo / hint / solution) | What I forgot |
|---|---|---|---|---|---|
| Today | 13 Nov 2026 | ⬜ | 14Mins| solo | First i forget to two variable when i look pervious hand written solved notes then i got the idea of comparing the currentSum, Overallsum and iteration from index 1 if the currentvalue is greater then currentsum and currentvalue means then update the currentvalue to currentvalue start the new subarray|
| 3-day | 15 Nov 2026 | ⬜ | | | |
| 2-week | 26 Nov 2026 | ⬜ | | | |
| 2-month | 11 Jan 2027 | ⬜ | | | |
