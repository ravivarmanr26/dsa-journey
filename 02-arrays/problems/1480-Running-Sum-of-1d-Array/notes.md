# Problem: Running Sum of 1d Array

## Problem Metadata

- **LeetCode:** 1480
- **Link:** https://leetcode.com/problems/running-sum-of-1d-array/
- **Difficulty:** Easy
- **Pattern:** Array Traversal, Prefix Sum, In-place Modification
- **Date solved:** 2026-12-30
- **Time taken:** Not recorded
- **Status:** Solved independently

---

## Quick Revision Card

**Question:** Given an array, calculate the running sum at every index. Each position should contain the sum of all elements from index `0` to the current index.

**Core idea:** Traverse the array once and add the previous running sum to the current element.

**Rule:**

```python
nums[i] = nums[i] + nums[i - 1]
```

**Answer:** Return the modified array.

**Initialization:** Start the loop at index `1` because the first element is already its own running sum.

**Complexity:** O(n) time, O(1) auxiliary space.

**Memory trick:** "Add the previous prefix sum to the current element."

---

## 1. Problem Understanding

### Explain the problem in my own words

We are given an array of integers, and we need to calculate the running sum of the array.

The running sum at each index is the sum of all elements from the beginning of the array up to that particular index.

To calculate it, I can traverse the array and update each element by adding the previous element's value.

Since the previous element is already updated with its running sum, I can use it directly without maintaining an additional variable.

I can modify the existing array and return it.

### What is given?

An array of integers named `nums`.

### What do we need to return?

An array where each element contains the sum of all original elements from index `0` up to that index.

---

## 2. Examples and Edge Cases

### Example 1

**Input:**

```python
nums = [1, 2, 3, 4]
```

**Output:**

```python
[1, 3, 6, 10]
```

**Explanation:**

- Index 0: 1
- Index 1: 1 + 2 = 3
- Index 2: 1 + 2 + 3 = 6
- Index 3: 1 + 2 + 3 + 4 = 10

### Example 2

**Input:**

```python
nums = [1, 1, 1, 1, 1]
```

**Output:**

```python
[1, 2, 3, 4, 5]
```

**Explanation:**

Each position contains the cumulative sum of all previous elements, including itself.

### Edge Cases

| Input | Expected Output | Reason |
|---|---|---|
| `[5]` | `[5]` | Single element |
| `[0, 0, 0]` | `[0, 0, 0]` | All zeros |
| `[1, 2, 3]` | `[1, 3, 6]` | Normal positive integers |
| `[-1, 2, -3]` | `[-1, 1, -2]` | Negative values |
| `[]` | `[]` | Empty array; implementation handles it |

---

## 3. Brute Force Approach

### My initial idea

A straightforward approach would be to calculate the sum from index `0` to the current index for every position.

For every index `i`, iterate from `0` to `i` and calculate the sum.

### Algorithm

1. Create an empty result array.
2. Iterate through every index of the input array.
3. Calculate the sum of all elements from index `0` to the current index.
4. Append that sum to the result array.
5. Return the result array.

### Why does it work?

For each position, we independently calculate the sum of all elements preceding it and including itself.

### Complexity

- **Time complexity:** O(n²) because we repeatedly calculate overlapping sums.
- **Auxiliary space:** O(n) for the result array.

### Limitations

We repeatedly calculate sums that were already calculated in previous iterations.

We can avoid this repeated work using the prefix sum approach.

---

## 4. Optimal Approach

### Pattern used

Prefix Sum + Array Traversal + In-place Modification.

### Key observation

The running sum at the current index can be calculated using:

```python
current running sum = current original value + previous running sum
```

Mathematically:

\[
prefix[i] = nums[i] + prefix[i-1]
\]

The important observation is that we can modify the original array.

After updating an element, it already contains its running sum. Therefore, we can use the previous element directly.

### Why is this approach better?

- We traverse the array only once.
- We avoid repeatedly calculating the same sums.
- We don't need an additional result array.
- We use constant auxiliary space.

### Algorithm

1. Start iterating from index `1`.
2. Add the previous element to the current element.
3. Update the current element with the calculated running sum.
4. Continue until the end of the array.
5. Return the modified array.

---

## 5. Important Variables

| Variable | Meaning | Initial Value |
|---|---|---|
| `nums` | Input array, modified to store running sums | Original array |
| `i` | Current array index | 1 |

There is no need for a separate `current` or `total` variable because the previous array element already contains the cumulative sum.

---

## 6. Python Solution

### My independently written solution

```python
class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        for i in range(1, len(nums)):
            nums[i] = nums[i] + nums[i-1]

        return nums
```

### Alternative implementation (Optional)

The same approach can be written using direct iteration over indices:

```python
class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        for i in range(1, len(nums)):
            nums[i] += nums[i - 1]

        return nums
```

Both implementations perform exactly the same operation.

The `+=` operator is simply shorthand for adding a value and assigning the result back.

---

## 7. Dry Run

**Input:**

```python
nums = [2, 4, 6, 8]
```

**Initial array:**

```python
nums = [2, 4, 6, 8]
```

### Step-by-step execution

| Index | Calculation | Updated array |
|---:|---|---|
| 0 | No operation | `[2, 4, 6, 8]` |
| 1 | 4 + 2 = 6 | `[2, 6, 6, 8]` |
| 2 | 6 + 6 = 12 | `[2, 6, 12, 8]` |
| 3 | 8 + 12 = 20 | `[2, 6, 12, 20]` |

**Final output:**

```python
[2, 6, 12, 20]
```

---

## 8. Complexity Analysis

| Complexity | Result | Explanation |
|---|---|---|
| Time | O(n) | We traverse the array once, starting from index 1. |
| Auxiliary space | O(1) | We modify the existing array without creating another data structure. |

### Why?

For an array of length `n`, the loop executes `n - 1` times.

Therefore:

\[
T(n) = O(n)
\]

We only use the loop variable and modify the existing array.

Therefore:

\[
S(n) = O(1)
\]

**Important distinction:** The input array itself requires O(n) storage, but that is not counted as auxiliary space. We are not allocating another O(n) array.

---

## 9. Correctness and Invariant

### What is guaranteed to be correct at every step?

At the beginning of each iteration at index `i`:

- All elements before index `i` already contain their correct running sums.
- The current element `nums[i]` still contains its original value.
- All elements after index `i` are still unchanged.

When we execute:

```python
nums[i] = nums[i] + nums[i-1]
```

The current element becomes the sum of all original elements from index `0` to index `i`.

### Why start from index 1?

The running sum at index `0` is simply the first element itself.

\[
prefix[0] = nums[0]
\]

There is no previous element to add.

Therefore, we start from index `1`.

### Why is the algorithm correct?

We can reason using induction:

1. **Initialization:** At index `0`, the running sum is already correct because it equals the first element.
2. **Maintenance:** Assuming the previous index contains the correct prefix sum, adding it to the current original element gives the correct prefix sum at the current index.
3. **Termination:** After processing the final index, every element contains its correct running sum.

Therefore, the algorithm produces the required result.

---

## 10. What I Learned

### Key insights

- Prefix Sum is an important array pattern.
- We can calculate cumulative sums using previously calculated results.
- In-place modification can eliminate the need for an additional result array.
- The previous element can store useful intermediate information.
- Starting from index `1` avoids unnecessary work on the first element.

### Mistakes I made

No implementation mistakes were identified in my solution.

### What would I do differently next time?

I would first look for opportunities to reuse already calculated information instead of creating additional variables or data structures.

I would also recognize the prefix sum pattern when a problem asks for cumulative sums or sums from the beginning of an array.

---

## 11. Common Mistakes / Traps

1. Starting the loop at index `0` and trying to access `nums[i-1]`.
2. Adding the original previous value instead of the previously calculated running sum.
3. Creating an unnecessary additional result array.
4. Forgetting to return the modified array.
5. Confusing the original array values with the updated prefix sums.
6. Assuming the original array remains unchanged after this implementation.

---

## 12. Explain Without Code

We can solve this problem using the prefix sum technique.

We start iterating from index `1` because the first element is already its own running sum.

For each subsequent index, we add the current element to the previous element.

The important point is that the previous element has already been updated with its running sum.

Therefore, adding the current original value to the previous running sum gives us the correct cumulative sum at the current index.

We repeat this process until we reach the end of the array and return the modified array.

This approach takes O(n) time and O(1) auxiliary space.

---

## 13. Important Interview Explanation (60 Seconds)

"I would solve this problem using the prefix sum technique.

We need to calculate the cumulative sum of the array at every index.

The first element is already its own running sum, so I start iterating from index 1.

For each subsequent element, I add the previous element to the current element.

Since I modify the array in place, the previous element already contains the previous running sum. Therefore, I can reuse it instead of maintaining an additional variable or creating another array.

After processing the entire array, I return the modified array.

The time complexity is O(n), since I traverse the array once, and the auxiliary space complexity is O(1), since I don't create an additional data structure."

---

## 14. Interview Follow-Up Questions

**Q1. What is a prefix sum?**

Answer: A prefix sum is the cumulative sum of elements from the beginning of an array up to a particular index.

**Q2. Why do we start the loop at index 1?**

Answer: Because the first element is already its own running sum. There is no previous element to add.

**Q3. Why can we use `nums[i-1]` directly?**

Answer: Because it has already been updated with the previous running sum.

**Q4. Why is the auxiliary space complexity O(1)?**

Answer: Because we modify the original array and don't create an additional data structure that grows with input size.

**Q5. What if we need to preserve the original array?**

Answer: We would create another result array and calculate the running sums there. That would require O(n) additional space.

**Q6. Can this algorithm handle negative numbers?**

Answer: Yes. Adding the previous prefix sum to the current value works with positive, negative, and zero values.

**Q7. Where else is the prefix sum pattern useful?**

Answer: It is useful in range sum queries, subarray sum problems, cumulative frequency calculations, and other array problems.

---

## 15. One-Line Memory Trick 🧠

"Previous element already has the prefix sum — add it to the current element."

---

## 16. Self-Test

Answer these questions from memory before reading the notes again.

- [ ] What does a running sum represent?
- [ ] What is the prefix sum pattern?
- [ ] Why do we start the loop from index 1?
- [ ] Why can we use `nums[i-1]` directly?
- [ ] Why don't we need an additional variable?
- [ ] What happens to the original array?
- [ ] What if we need to preserve the input?
- [ ] Can the approach handle negative numbers?
- [ ] What is the time complexity?
- [ ] What is the auxiliary space complexity?
- [ ] Can I write the implementation without looking at the notes?
- [ ] Can I explain the algorithm in 60 seconds?

---

## 17. Revision Schedule

- [ ] **3-day revision:** 2027-01-02
- [ ] **2-week revision:** 2027-01-13
- [ ] **2-month revision:** 2027-02-28

### Revision Results

| Revision | Could solve without notes? | Confidence (1–5) | What needs improvement? |
|---|---|---|---|
| 3-day | | | |
| 2-week | | | |
| 2-month | | | |

---

## 18. GitHub Checklist

- [ ] Solution written and tested
- [ ] Notes completed
- [ ] Edge cases tested
- [ ] Complexity analysis documented
- [ ] Solution committed
- [ ] Notes committed
- [ ] Pushed successfully




---

**End of Problem Notes**
