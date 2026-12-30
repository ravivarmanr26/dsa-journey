# Problem: Max Consecutive Ones

## Problem Metadata

- **LeetCode:** 485
- **Difficulty:** Easy
- **Pattern:** Array Traversal, Counting, Running Maximum
- **Date solved:** 2026-12-30
- **Time taken:** Not recorded
- **Status:** Solved independently

---

## Quick Revision Card

**Question:** Find the maximum number of consecutive `1`s in a binary array.

**Core idea:** Traverse the array once, maintaining the count of consecutive ones and the maximum count found so far.

**Rule:**
- If `nums[i] == 1`: increment `current`.
- If `nums[i] == 0`: update `maxcons` and reset `current` to `0`.

**Answer:** `max(current, maxcons)`

**Why the final comparison?** The last consecutive sequence might end at the end of the array without encountering a zero.

**Initialization:**
- `current = 0`
- `maxcons = 0`

**Complexity:** O(n) time, O(1) auxiliary space.

**Memory trick:** "Count ones, reset on zero, remember the maximum."

---

## 1. Problem Understanding

Given a binary array containing only `0`s and `1`s, find the maximum number of consecutive `1`s.

In my own words:

I need to iterate through the array and count how many consecutive ones appear.

Whenever I encounter a zero, the current consecutive sequence ends. I need to compare its count with the maximum count found so far and reset the current count.

I continue this until I reach the end of the array.

---

## 2. Examples and Edge Cases

### Example 1

**Input:**
```python
nums = [1, 1, 0, 1, 1, 1]
```

**Output:**
```python
3
```

**Explanation:**

There are two groups of consecutive ones:
- First group: 2 consecutive ones.
- Second group: 3 consecutive ones.

The maximum is 3.

### Example 2

**Input:**
```python
nums = [1, 0, 1, 1, 0, 1]
```

**Output:**
```python
2
```

**Explanation:**

The maximum consecutive sequence contains two ones.

### Edge cases

| Input | Expected output | Reason |
|---|---:|---|
| `[1]` | 1 | Single one |
| `[0]` | 0 | Single zero |
| `[1, 1, 1, 1]` | 4 | All ones |
| `[0, 0, 0, 0]` | 0 | All zeros |
| `[1, 0, 1, 0, 1]` | 1 | Alternating values |
| `[1, 1, 0, 1, 1, 1]` | 3 | Final sequence is the maximum |

---

## 3. Brute Force Approach

### My initial idea

Initially, I thought about counting each consecutive sequence and storing the counts in a list.

However, storing every consecutive sequence is unnecessary because I only need the largest count.

### A basic brute-force alternative

For every position containing a `1`:
1. Start counting consecutive ones.
2. Continue until a zero or the end of the array.
3. Update the maximum.
4. Repeat from the next position.

**Why it works:** It examines the consecutive sequence starting at every possible position.

**Time complexity:** O(n²) in the worst case.

**Auxiliary space:** O(1).

**Why it is unnecessary:** We can solve the problem in one traversal without repeatedly scanning the same elements.

---

## 4. Optimal Approach

### Pattern used

Array Traversal + Running Counter + Maximum Tracking.

### Key observation

We don't need to store every consecutive sequence.

We only need two integer variables:
- One to track the current consecutive sequence.
- Another to track the maximum consecutive sequence found so far.

### Why this approach is better

Every element is visited exactly once.

We don't need nested loops or an additional list.

### Algorithm

1. Initialize `maxcons = 0` and `current = 0`.
2. Iterate through the array.
3. If the current element is `1`, increment `current`.
4. If the current element is `0`:
   - Compare `current` with `maxcons`.
   - Update `maxcons` if necessary.
   - Reset `current = 0`.
5. After completing the loop, return `max(current, maxcons)`.

The final comparison handles a consecutive sequence that reaches the end of the array.

---

## 5. Important Variables

| Variable | Meaning |
|---|---|
| `current` | Tracks the number of consecutive ones in the current sequence. |
| `maxcons` | Tracks the maximum length among completed consecutive sequences. |
| `nums[i]` | Current element being examined. |
| `i` | Current array index. |

---

## 6. Python Solution

### My independently written solution

```python
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        maxcons = 0
        current = 0

        for i in range(len(nums)):
            if nums[i] == 1:
                current += 1
            elif nums[i] == 0:
                maxcons = max(current, maxcons)
                current = 0

        return max(current, maxcons)
```

### Alternative implementation

An alternative is to update `maxcons` every time we encounter a `1`.

```python
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        maxcons = 0
        current = 0

        for num in nums:
            if num == 1:
                current += 1
                maxcons = max(maxcons, current)
            else:
                current = 0

        return maxcons
```

**Key difference:**

- My implementation updates the maximum when a sequence ends.
- The alternative updates the maximum while the sequence is growing.

Both approaches are correct and have O(n) time and O(1) auxiliary space.

---

## 7. Dry Run

Using my original implementation:

**Input:**
```python
nums = [1, 1, 0, 1, 1, 1, 0, 1]
```

Initial values:

```python
current = 0
maxcons = 0
```

| Element | current | maxcons | Explanation |
|---:|---:|---:|---|
| 1 | 1 | 0 | Increment current |
| 1 | 2 | 0 | Increment current |
| 0 | 0 | 2 | Update maximum and reset |
| 1 | 1 | 2 | Increment current |
| 1 | 2 | 2 | Increment current |
| 1 | 3 | 2 | Increment current |
| 0 | 0 | 3 | Update maximum and reset |
| 1 | 1 | 3 | Increment current |

At the end:

```python
return max(1, 3)
```

**Output:**
```python
3
```

---

## 8. Complexity Analysis

| Complexity | Result | Explanation |
|---|---|---|
| Time | O(n) | We traverse the array exactly once. |
| Auxiliary space | O(1) | We maintain only two integer variables. |

There is no additional data structure whose size depends on the input.

---

## 9. Correctness and Invariant

### What is guaranteed to be correct at every step?

Two important properties are maintained:

**Invariant 1 — `current`:**

It represents the length of the consecutive sequence of ones ending at the current position.

When a zero is encountered, this value becomes zero because the previous sequence has ended.

**Invariant 2 — `maxcons`:**

It represents the largest consecutive sequence that has already ended at a zero in the portion of the array processed so far.

At the end of the loop, the final sequence might not have ended with zero.

Therefore:

```python
max(current, maxcons)
```

gives the maximum consecutive ones in the entire array.

### Why is updating the maximum on every `1` also correct?

A consecutive sequence is already valid before it ends.

For example:

```python
nums = [1, 1, 1, 0]
```

When we encounter the third `1`, we already know that three consecutive ones exist.

The next zero only terminates the sequence. It doesn't invalidate the three consecutive ones.

---

## 10. What I Learned

### Key insights

- A single traversal is sufficient for this problem.
- Two integer variables are enough to maintain the required information.
- We don't need to store every consecutive sequence.
- A running counter can track a sequence.
- A running maximum can track the best result.
- The location of the reset condition matters.
- Updating the maximum during a sequence is safe because the sequence already exists.

### Mistake I made

In my first attempt, I wrote:

```python
if current > maxcons:
    maxcons = current
    current = 0
```

This was incorrect because I reset `current` whenever I found a new maximum.

However, finding a new maximum doesn't mean the consecutive sequence has ended.

I also forgot to reset `current` when encountering zero.

**Correction:** Reset `current` only when the current element is zero.

---

## 11. Common Mistakes / Traps

1. Resetting the current counter whenever a new maximum is found.
2. Forgetting to reset the current counter when encountering zero.
3. Returning only `maxcons` in an implementation that updates it only when a sequence ends.
4. Forgetting that the final consecutive sequence might reach the end of the array.
5. Using a list to store all consecutive counts when only the maximum is required.
6. Confusing the array index `i` with the array value `nums[i]`.

---

## 12. Explain Without Code

We can solve this problem by traversing the array once.

We maintain two variables. One tracks the number of consecutive ones currently encountered, and the other tracks the maximum number of consecutive ones found so far.

Whenever we encounter a one, we increment the current counter.

Whenever we encounter a zero, the current sequence ends. We compare its length with the maximum and reset the current counter.

After processing the entire array, we compare both counters one final time because the last sequence might not have ended with zero.

This approach takes O(n) time and O(1) auxiliary space.

---

## 13. Important Interview Explanation (60 seconds)

"I'll solve this using a single-pass array traversal.

I'll maintain two integer variables: `current` and `maxcons`.

The `current` variable tracks the consecutive ones in the current sequence, while `maxcons` tracks the maximum consecutive ones found so far.

When I encounter a one, I increment the current counter.

When I encounter a zero, I compare the current count with the maximum and reset the current counter to zero.

After the traversal, I return the maximum of both variables because the final sequence might extend to the end of the array.

Since I visit every element exactly once, the time complexity is O(n), and since I use only two variables, the auxiliary space complexity is O(1)."

---

## 14. Interview Follow-Up Questions (with answers)

**Q1. Why do we need two variables?**

`current` tracks the ongoing consecutive sequence, while `maxcons` remembers the maximum sequence found so far.

**Q2. Why do we reset `current` when we encounter zero?**

Because zero breaks the consecutive sequence of ones.

**Q3. Why do we need the final comparison in my implementation?**

Because the last sequence might reach the end of the array without encountering zero. Its count might not have been added to `maxcons`.

**Q4. Can we solve this without an additional list?**

Yes. Two integer variables are sufficient, giving O(1) auxiliary space.

**Q5. Can we solve this in one pass?**

Yes. Each element is processed exactly once.

**Q6. Why is updating the maximum whenever we encounter one safe?**

Because every additional one extends a valid consecutive sequence. The sequence doesn't need to end before its current length can be considered a valid maximum.

---

## 15. One-Line Memory Trick 🧠

"Count consecutive ones, reset on zero, and keep track of the maximum."

---

## 16. Self-Test

Answer these questions from memory before reading the notes again.

- [ ] Why do we need both `current` and `maxcons`?
- [ ] Why must we reset `current` only when encountering zero?
- [ ] Why does my implementation need a final comparison?
- [ ] Why can the alternative implementation return `maxcons` directly?
- [ ] What happens when the entire array contains only ones?
- [ ] What are the time and auxiliary space complexities?
- [ ] Can I explain the solution without looking at the code?

---

## 17. Revision Schedule

- [ ] **3-day revision:** 2027-01-02
- [ ] **2-week revision:** 2027-01-13
- [ ] **2-month revision:** 2027-02-28

During revision, attempt to write the solution from memory before reading this document.

---

## 18. GitHub Checklist

- [ ] Solution committed
- [ ] Notes committed
- [ ] Pushed successfully

