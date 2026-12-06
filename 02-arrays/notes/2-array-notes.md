# Arrays: Roadmap & Problem List

Topic 02 of the DSA plan. 66 LeetCode problems: the 53 from the roadmap in 4 levels, plus 13 from my own list. Planned to finish by 30 Nov 2026.

## 1. Why Arrays First

- **Everything is built on arrays.** Strings, matrices, DP tables, heaps and hash tables are all arrays underneath. Once you can read an array problem, the rest of DSA gets easier.
- **You don't need 500 problems.** About 8 to 10 patterns cover almost every array question. A "new" problem is usually one you have already solved, with a different story around it.
- **Getting stuck is the training.** Struggle for 20 to 30 minutes before you look at a hint. Reading the solution right away feels like understanding, but it is gone by next week.
- **Small and daily wins.** One problem a day with a good note beats ten problems in one weekend that you never revisit.

> **Remember:** the goal is not to finish the list. The goal is to look at a new problem and say "I know which pattern this is, and why."

## 2. How to Use This List

- **Where to start:** Maximum Subarray (LC 53) is already done. Follow the Planned Date column; the first open problem is LC 747.
- **Core vs bonus:** Do every Core problem. Bonus problems give extra practice on the same pattern; do them if the pattern still feels shaky.
- **Moving up a level:** Move up when you need less and less help, not when the count is done.
- **Revisit:** Re-solve each problem from a blank editor after 3 days, 2 weeks and 2 months. Tick the revisit columns as you go.
- **Status:** Solved alone / Used hint / Read solution. Used hint and Read solution problems get revisited first, on Sunday.

## 3. Problem List

### Level 1: Foundation

*One pass, a few variables, simple in-place tricks. Goal: read any array and track state without mistakes.*

| Done | # | Problem | LC | Level | Pattern | Type | Planned |
|---|---|---|---|---|---|---|---|
| ⬜ | 1 | [Largest Number At Least Twice of Others](https://leetcode.com/problems/largest-number-at-least-twice-of-others/) | 747 | Easy | Traversal, track max | Core | Thu 12 Nov |
| ⬜ | 2 | [Third Maximum Number](https://leetcode.com/problems/third-maximum-number/) | 414 | Easy | Track multiple states | Core | Fri 13 Nov |
| ⬜ | 3 | [Monotonic Array](https://leetcode.com/problems/monotonic-array/) | 896 | Easy | Traversal + condition | Core | Fri 13 Nov |
| ⬜ | 4 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | 26 | Easy | Slow/fast pointers | Core | Fri 13 Nov |
| ⬜ | 5 | [Remove Element](https://leetcode.com/problems/remove-element/) | 27 | Easy | Slow/fast pointers | Bonus | Fri 13 Nov |
| ⬜ | 6 | [Move Zeroes](https://leetcode.com/problems/move-zeroes/) | 283 | Easy | In-place, two pointers | Core | Sat 14 Nov |
| ⬜ | 7 | [Missing Number](https://leetcode.com/problems/missing-number/) | 268 | Easy | Sum / XOR | Core | Sat 14 Nov |
| ⬜ | 8 | [Single Number](https://leetcode.com/problems/single-number/) | 136 | Easy | XOR | Core | Sat 14 Nov |
| ⬜ | 9 | [Majority Element](https://leetcode.com/problems/majority-element/) | 169 | Easy | Counting, then Boyer-Moore | Core | Sat 14 Nov |
| ⬜ | 10 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | 217 | Easy | HashSet | Bonus | Optional |

### Level 2: Core Patterns

*The first real patterns: Kadane, prefix sum, HashMap, two pointers, binary search.*

| Done | # | Problem | LC | Level | Pattern | Type | Planned |
|---|---|---|---|---|---|---|---|
| ✅ | 11 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) *(Already solved)* | 53 | Medium | Kadane | Core | Thu 12 Nov |
| ⬜ | 12 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) *(Start here)* | 121 | Easy | Running minimum | Core | Tue 17 Nov |
| ⬜ | 13 | [Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/) | 122 | Medium | Greedy | Bonus | Optional |
| ⬜ | 14 | [Max Consecutive Ones](https://leetcode.com/problems/max-consecutive-ones/) | 485 | Easy | Running state | Core | Tue 17 Nov |
| ⬜ | 15 | [Running Sum of 1d Array](https://leetcode.com/problems/running-sum-of-1d-array/) | 1480 | Easy | Prefix sum | Core | Tue 17 Nov |
| ⬜ | 16 | [Find Pivot Index](https://leetcode.com/problems/find-pivot-index/) | 724 | Easy | Prefix sum | Core | Wed 18 Nov |
| ⬜ | 17 | [Two Sum](https://leetcode.com/problems/two-sum/) | 1 | Easy | HashMap | Core | Wed 18 Nov |
| ⬜ | 18 | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | 88 | Easy | Two pointers from the back | Core | Thu 19 Nov |
| ⬜ | 19 | [Intersection of Two Arrays](https://leetcode.com/problems/intersection-of-two-arrays/) | 349 | Easy | HashSet | Core | Thu 19 Nov |
| ⬜ | 20 | [Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/) | 977 | Easy | Two pointers, both ends | Core | Thu 19 Nov |
| ⬜ | 21 | [Binary Search](https://leetcode.com/problems/binary-search/) | 704 | Easy | Binary search | Bonus | Optional |
| ⬜ | 22 | [Plus One](https://leetcode.com/problems/plus-one/) | 66 | Easy | Index manipulation | Bonus | Optional |

### Level 3: Medium

*Combining patterns: sort + two pointers, prefix/suffix, intervals, greedy, 2D arrays.*

| Done | # | Problem | LC | Level | Pattern | Type | Planned |
|---|---|---|---|---|---|---|---|
| ⬜ | 23 | [3Sum](https://leetcode.com/problems/3sum/) | 15 | Medium | Sort + two pointers | Core | Sat 21 Nov |
| ⬜ | 24 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | 11 | Medium | Two pointers, greedy | Core | Sat 21 Nov |
| ⬜ | 25 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | 238 | Medium | Prefix / suffix | Core | Sat 21 Nov |
| ⬜ | 26 | [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | 560 | Medium | Prefix sum + HashMap | Core | Mon 23 Nov |
| ⬜ | 27 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | 128 | Medium | HashSet | Core | Mon 23 Nov |
| ⬜ | 28 | [Rotate Array](https://leetcode.com/problems/rotate-array/) | 189 | Medium | Reversal | Core | Mon 23 Nov |
| ⬜ | 29 | [Sort Colors](https://leetcode.com/problems/sort-colors/) | 75 | Medium | Dutch National Flag | Core | Tue 24 Nov |
| ⬜ | 30 | [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | 152 | Medium | Running max / min | Core | Tue 24 Nov |
| ⬜ | 31 | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | 56 | Medium | Sort + greedy | Core | Wed 25 Nov |
| ⬜ | 32 | [Jump Game](https://leetcode.com/problems/jump-game/) | 55 | Medium | Greedy | Core | Wed 25 Nov |
| ⬜ | 33 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | 33 | Medium | Binary search | Bonus | Optional |
| ⬜ | 34 | [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | 153 | Medium | Binary search | Bonus | Optional |
| ⬜ | 35 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | 347 | Medium | Frequency map, buckets | Bonus | Optional |
| ⬜ | 36 | [Jump Game II](https://leetcode.com/problems/jump-game-ii/) | 45 | Medium | Greedy ranges | Bonus | Optional |
| ⬜ | 37 | [Insert Interval](https://leetcode.com/problems/insert-interval/) | 57 | Medium | Intervals | Bonus | Optional |
| ⬜ | 38 | [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) | 73 | Medium | 2D in-place markers | Bonus | Wed 25 Nov |
| ⬜ | 39 | [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | 54 | Medium | 2D boundaries | Bonus | Optional |

### Level 4: Strong Medium

*Interview-level problems: sliding window, index as hash, cycle detection, harder Kadane and prefix sums.*

| Done | # | Problem | LC | Level | Pattern | Type | Planned |
|---|---|---|---|---|---|---|---|
| ⬜ | 40 | [Contiguous Array](https://leetcode.com/problems/contiguous-array/) *(Free version of premium 'Longest Subarray With Sum K')* | 525 | Medium | Prefix sum + HashMap | Core | Thu 26 Nov |
| ⬜ | 41 | [Subarray Product Less Than K](https://leetcode.com/problems/subarray-product-less-than-k/) | 713 | Medium | Sliding window | Core | Fri 27 Nov |
| ⬜ | 42 | [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | 209 | Medium | Sliding window | Core | Fri 27 Nov |
| ⬜ | 43 | [Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/) | 1004 | Medium | Sliding window | Bonus | Optional |
| ⬜ | 44 | [Next Permutation](https://leetcode.com/problems/next-permutation/) | 31 | Medium | In-place reasoning | Core | Fri 27 Nov |
| ⬜ | 45 | [Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) | 287 | Medium | Fast/slow cycle detection | Core | Sat 28 Nov |
| ⬜ | 46 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | 42 | Hard | Two pointers, prefix max | Core | Sat 28 Nov |
| ⬜ | 47 | [First Missing Positive](https://leetcode.com/problems/first-missing-positive/) | 41 | Hard | Index as hash | Core | Mon 30 Nov |
| ⬜ | 48 | [Maximum Sum Circular Subarray](https://leetcode.com/problems/maximum-sum-circular-subarray/) | 918 | Medium | Kadane extension | Core | Sat 28 Nov |
| ⬜ | 49 | [Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) | 974 | Medium | Prefix sum + modulo | Bonus | Optional |
| ⬜ | 50 | [Car Pooling](https://leetcode.com/problems/car-pooling/) | 1094 | Medium | Difference array | Bonus | Optional |
| ⬜ | 51 | [Find All Duplicates in an Array](https://leetcode.com/problems/find-all-duplicates-in-an-array/) | 442 | Medium | Index marking | Bonus | Optional |
| ⬜ | 52 | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) *(Easier after Stacks)* | 739 | Medium | Monotonic stack | Bonus | Optional |
| ⬜ | 53 | [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) *(Easier after Stacks)* | 84 | Hard | Monotonic stack | Bonus | Optional |

### Extra: From My List

*Problems added from my own LeetCode list. They're all in the daily plan.*

| Done | # | Problem | LC | Level | Pattern | Type | Planned |
|---|---|---|---|---|---|---|---|
| ⬜ | 54 | [Duplicate Zeros](https://leetcode.com/problems/duplicate-zeros/) | 1089 | Easy | In-place shift from the back | Core | Mon 16 Nov |
| ⬜ | 55 | [Height Checker](https://leetcode.com/problems/height-checker/) | 1051 | Easy | Counting sort, then compare | Core | Mon 16 Nov |
| ⬜ | 56 | [Make Two Arrays Equal by Reversing Subarrays](https://leetcode.com/problems/make-two-arrays-equal-by-reversing-subarrays/) | 1460 | Easy | Frequency count | Core | Mon 16 Nov |
| ⬜ | 57 | [Kth Distinct String in an Array](https://leetcode.com/problems/kth-distinct-string-in-an-array/) | 2053 | Easy | HashMap counting | Core | Mon 16 Nov |
| ⬜ | 58 | [Pascal's Triangle](https://leetcode.com/problems/pascals-triangle/) | 118 | Easy | 2D array building | Core | Tue 17 Nov |
| ⬜ | 59 | [Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/) | 643 | Easy | Fixed-size sliding window | Core | Wed 18 Nov |
| ⬜ | 60 | [Search Insert Position](https://leetcode.com/problems/search-insert-position/) | 35 | Easy | Binary search | Core | Fri 20 Nov |
| ⬜ | 61 | [Rearrange Array Elements by Sign](https://leetcode.com/problems/rearrange-array-elements-by-sign/) | 2149 | Medium | Two index pointers (even/odd slots) | Core | Fri 20 Nov |
| ⬜ | 62 | [Sort Array by Increasing Frequency](https://leetcode.com/problems/sort-array-by-increasing-frequency/) | 1636 | Easy | Frequency map + custom sort | Core | Fri 20 Nov |
| ⬜ | 63 | [Rotate Image](https://leetcode.com/problems/rotate-image/) | 48 | Medium | Transpose + reverse rows | Core | Tue 24 Nov |
| ⬜ | 64 | [Majority Element II](https://leetcode.com/problems/majority-element-ii/) | 229 | Medium | Extended Boyer-Moore voting | Core | Thu 26 Nov |
| ⬜ | 65 | [Sort an Array](https://leetcode.com/problems/sort-an-array/) | 912 | Medium | Merge sort / heap sort | Core | Thu 26 Nov |
| ⬜ | 66 | [Range Sum of Sorted Subarray Sums](https://leetcode.com/problems/range-sum-of-sorted-subarray-sums/) | 1508 | Medium | Prefix sum + sorting | Core | Mon 30 Nov |

## 4. Routine for Every Problem

Understand → Attempt → Get stuck → Reason → Solve → Explain → Note → Revisit.

1. **Restate it.** Say the input, output and constraints in your own words. List edge cases: empty array, one element, all negatives, duplicates.
2. **Brute force first.** Write the simple O(n²) idea. It gives a correct baseline and shows where work is repeated.
3. **Find the waste.** What do you recompute or rescan? Repeated sums → prefix sum. Repeated lookups → hash. Sorted input → two pointers or binary search.
4. **Use the constraints.** n ≤ 10⁵ needs O(n) or O(n log n). n ≤ 20 allows brute force or bitmask.
5. **Dry-run by hand.** Trace a small example with the variables written down, before you code.
6. **Explain it out loud.** If you can't explain why it works in 2 minutes, you don't own it yet.
7. **Write the note** (template below) and save it in 02-arrays/problems/.
8. **Revisit** after 3 days, 2 weeks and 2 months.

## 5. Pattern Recognition Signals

| If you see… | Think… |
|---|---|
| Contiguous subarray, max or min sum | Kadane, prefix sum |
| Sorted array, find a pair or triplet | Two pointers |
| Longest / shortest subarray with a condition | Sliding window |
| Count subarrays with sum K | Prefix sum + HashMap |
| Duplicate or missing number, values in 1..n | Index as hash, XOR, cycle detection |
| Sorted or rotated, "find in O(log n)" | Binary search |
| Overlapping ranges | Sort, then greedy merge |
| Next greater or smaller element | Monotonic stack |
| Modify in place, O(1) extra space | Slow/fast pointers, reversal |
| Many range updates, then read once | Difference array |

## 6. Techniques in Two Lines Each

| Technique | Idea | Practice on (LC) |
|---|---|---|
| **Traversal / state tracking** | Scan once, keep a few variables (max, second max, count). The base of every other technique. | 747, 414, 896 |
| **Two pointers (opposite ends)** | One pointer at each end, move inward based on a condition. Works on sorted or symmetric problems; cuts O(n²) to O(n). | 977, 11, 15 |
| **Slow / fast pointers** | Fast scans, slow marks where the next valid element goes. Used for in-place removal and cycle detection. | 26, 283, 287 |
| **Prefix sum** | Precompute running totals so any range sum is prefix[r] − prefix[l−1] in O(1). With a HashMap it counts subarrays with a given sum. | 1480, 724, 560 |
| **Prefix / suffix products** | Build "everything to my left" and "everything to my right" in two passes. Avoids division and recomputation. | 238, 42 |
| **Kadane's algorithm** | At each index, extend the previous subarray or start fresh, whichever is larger. Best contiguous subarray in O(n) time, O(1) space. | 53, 152, 918 |
| **HashMap / HashSet** | Trade O(n) memory for O(1) "have I seen this?" or "does the complement exist?". Turns nested loops into one pass. | 1, 217, 128 |
| **Sliding window** | Grow the right edge; shrink the left edge when the window breaks a rule. Each element enters and leaves once, so O(n). | 643, 209, 713 |
| **Sorting + greedy** | Sort so related items sit together, then make the locally best choice. Intervals, merging, "minimum number of…". | 56, 57, 55 |
| **Binary search** | Halve the search space using sorted order or a monotonic condition. Also works on the answer, not only on indexes. | 704, 35, 33 |
| **Dutch National Flag** | Keep low, mid and high regions and swap elements into place in one pass. Sorts three categories in O(n), O(1) space. | 75 |
| **Boyer-Moore voting / XOR** | Voting cancels different elements so the majority survives. XOR cancels equal pairs so the single value remains. | 169, 229, 136 |
| **Index as hash** | When values are in 1..n, store "seen" in the array itself (flip the sign, or swap into position). O(1) extra space. | 41, 442 |
| **Monotonic stack** | Keep a stack that is always increasing or decreasing; pop when the order breaks. Next greater/smaller element in O(n). | 739, 84 |
| **Reversal for rotation** | Reverse the whole array, then reverse the two parts. Rotates in place with O(1) space. | 189, 48 |

## 7. Common Mistakes

- **Off-by-one** in loops and window edges. Write the invariant down: is it [l, r] or [l, r)?
- **Missing edge cases:** empty array, single element, all negatives, all equal values.
- **Changing the array while iterating** over it without thinking about which indexes are still valid.
- **Integer overflow** in sums and products (Java, C++). Use long when values can be large.
- **Not skipping duplicates** in 3Sum-style problems, so the answer has repeated triplets.
- **Jumping to the optimal solution** without a brute force, and then not being able to explain why it is correct.

## 8. My Rules

1. Spend up to 40 minutes deriving the solution before looking for hints.
2. Don't open the solution right away. Use up your own reasoning first.
3. When stuck, take one hint at a time, not the full answer.
4. Understanding matters more than the number of problems solved.
5. Re-solving on my own matters more than re-reading old notes.
6. Track consistency, time per problem and improvement, every day.

## 9. Note Template (after every problem)

| Field | What to write |
|---|---|
| **Problem** | Name + LC number |
| **Pattern** | e.g. Prefix sum + HashMap |
| **Brute force** | The simple idea and its complexity |
| **Core idea** | The key insight in 1 or 2 sentences |
| **Time** | O(…) and why |
| **Auxiliary space** | O(…) and why |
| **Recognition signal** | What in the problem statement points to this pattern? |
| **Important mistake** | What went wrong, or what nearly did |
| **Solved how** | Solved alone / Used hint / Read solution · time taken |

> **Keep going.** Every problem you struggle with today is one you will recognise in an interview.
