# 1. Time Complexity, Space Complexity & Auxiliary Space

## 1.1 Why do we need complexity analysis?

When solving a problem, getting the correct answer is only the first requirement.

We also need to ask:

> **How much time and memory does this solution require as the input becomes large?**

Two solutions can produce exactly the same answer but behave very differently for large input.

Example:

```text
Solution A → O(n)
Solution B → O(n²)
```

For a small input, both may feel fast.

For a large input, `O(n²)` can become extremely slow.

So complexity analysis helps us:

* Compare different solutions.
* Predict whether a solution will scale.
* Choose an appropriate algorithm.
* Understand the effect of input size.
* Explain our solution during interviews.
* Identify bottlenecks before running the code.

---

# 1.2 What is Time Complexity?

**Time complexity describes how the amount of work performed by an algorithm grows as the input size `n` grows.**

It does **not** usually mean:

> "This algorithm takes exactly 2 seconds."

Instead, it asks:

> "How does the amount of computation grow when the input becomes larger?"

We usually express this using **Big-O notation**.

Common complexities:

```text
O(1)        Constant
O(log n)    Logarithmic
O(n)        Linear
O(n log n)  Linearithmic
O(n²)       Quadratic
O(2ⁿ)       Exponential
O(n!)       Factorial
```

General rule:

> **Asymptotically, smaller growth is better.**

---

# 1.3 What is `n`?

`n` usually represents the **input size**.

For an array:

```python
nums = [1, 2, 3, 4, 5]
```

`n = len(nums) = 5`

For a string:

```python
s = "hello"
```

`n = len(s) = 5`

For a matrix, the input size may involve rows and columns:

```text
rows = m
columns = n
```

So complexity might be:

```text
O(m × n)
```

Do not blindly assume every problem's input size is called `n`.

---

# 1.4 How to calculate Time Complexity

The basic question is:

> **How many times does the important work execute as a function of `n`?**

## Case 1 — Constant work

```python
x = nums[0]
```

One operation regardless of array size.

```text
Time = O(1)
```

---

## Case 2 — One loop

```python
for num in nums:
    print(num)
```

If there are `n` elements, the loop runs `n` times.

```text
Time = O(n)
```

### Mental trigger

> One complete pass through `n` elements → usually `O(n)`.

---

## Case 3 — Two sequential loops

```python
for num in nums:
    print(num)

for num in nums:
    print(num)
```

First loop:

```text
O(n)
```

Second loop:

```text
O(n)
```

Total:

```text
O(n) + O(n)
= O(2n)
= O(n)
```

### Important

Constants are ignored in Big-O.

```text
O(2n) → O(n)
O(5n) → O(n)
O(100n) → O(n)
```

Because we care about the **growth rate**, not the constant multiplier.

---

# 1.5 Nested loops

```python
for i in range(n):
    for j in range(n):
        print(i, j)
```

Outer loop:

```text
n
```

For every outer iteration, inner loop runs:

```text
n
```

Total:

```text
n × n = n²
```

Therefore:

```text
Time = O(n²)
```

### Mental trigger

> **Nested loops over the same `n` → usually `O(n²)`.**

---

# 1.6 Three nested loops

```python
for i in range(n):
    for j in range(n):
        for k in range(n):
            print(i, j, k)
```

Work:

```text
n × n × n
= n³
```

Therefore:

```text
O(n³)
```

---

# 1.7 Nested loops with different sizes

Suppose:

```python
for i in range(m):
    for j in range(n):
        print(i, j)
```

The outer loop runs `m` times.

The inner loop runs `n` times.

Therefore:

```text
O(m × n)
```

Do not automatically write `O(n²)` unless both dimensions are actually `n`.

---

# 1.8 Loops that shrink the problem

Consider:

```python
i = n

while i > 0:
    i = i // 2
```

Values approximately become:

```text
n
n/2
n/4
n/8
n/16
...
1
```

How many times can you divide by 2 before reaching 1?

Approximately:

```text
log₂(n)
```

Therefore:

```text
Time = O(log n)
```

### Mental trigger

When the input/problem size is repeatedly:

```text
divided by 2
halved
cut in half
```

think:

```text
O(log n)
```

This is the fundamental reason Binary Search is `O(log n)`.

---

# 1.9 Loop that grows exponentially

Example:

```python
i = 1

while i < n:
    i *= 2
```

Values:

```text
1
2
4
8
16
32
...
n
```

The number of iterations is:

```text
O(log n)
```

So both:

```text
n → n/2 → n/4 → ...
```

and:

```text
1 → 2 → 4 → 8 → ...
```

can produce logarithmic complexity.

---

# 1.10 Different operations inside a loop

Consider:

```python
for num in nums:
    x = num
    y = num * 2
    z = x + y
```

There are several constant-time operations inside each iteration.

But the loop still runs `n` times.

Therefore:

```text
O(n)
```

Not:

```text
O(3n)
```

because:

```text
O(3n) = O(n)
```

---

# 1.11 The most important Big-O simplification rules

### Rule 1 — Drop constants

```text
O(2n) → O(n)
O(100n) → O(n)
```

### Rule 2 — Keep the fastest-growing term

If:

```text
O(n² + n)
```

then:

```text
O(n²)
```

Because `n²` grows faster than `n`.

Similarly:

```text
O(n³ + n² + n)
→ O(n³)
```

### Rule 3 — Sequential operations add

```text
O(n) + O(n)
→ O(n)
```

```text
O(n²) + O(n)
→ O(n²)
```

### Rule 4 — Nested independent work multiplies

```text
O(n) × O(n)
→ O(n²)
```

---

# 1.12 Best case, Average case and Worst case

An algorithm can behave differently depending on the input.

Consider Linear Search:

```python
for i in range(len(nums)):
    if nums[i] == target:
        return i
```

If:

```text
nums = [5, 10, 20, 30, 40]
target = 5
```

We find it immediately.

```text
Best case = O(1)
```

If the target is near the end:

```text
Worst case = O(n)
```

In interviews, when someone simply asks:

> "What is the time complexity?"

You should generally discuss the **worst-case complexity**, unless the problem specifically asks for another case.

---

# 1.13 What is Space Complexity?

Space complexity describes:

> **How much additional memory an algorithm requires as the input grows.**

Example:

```python
x = 10
y = 20
```

Only a fixed amount of extra memory is used.

```text
Space = O(1)
```

Now:

```python
result = []

for num in nums:
    result.append(num)
```

If `nums` contains `n` elements, `result` can contain `n` elements.

```text
Space = O(n)
```

---

# 1.14 Auxiliary Space

This distinction is important.

### Auxiliary space

> **Extra memory used by the algorithm, excluding the input itself.**

Example:

```python
def find_max(nums):
    max_value = nums[0]

    for num in nums:
        if num > max_value:
            max_value = num

    return max_value
```

The input array already exists.

We only create:

```text
max_value
num
```

These are constant extra variables.

Therefore:

```text
Auxiliary Space = O(1)
```

---

# 1.15 Space complexity vs Auxiliary space

Be precise.

Suppose:

```python
def copy_array(nums):
    result = []

    for num in nums:
        result.append(num)

    return result
```

The input:

```text
nums → O(n)
```

The additional array:

```text
result → O(n)
```

So depending on the convention being used:

```text
Total space involving input + output → O(n)
Auxiliary/additional space → O(n)
```

In most coding interviews, when discussing an algorithm's **extra space**, what matters is the memory you allocate beyond the input.

---

# 1.16 In-place algorithms

An algorithm is generally called **in-place** when it modifies the input using only constant or very small additional memory.

Example:

```python
def move_zeroes(nums):
    ...
```

If we modify `nums` directly and use only a few variables:

```text
Time  = O(n)
Space = O(1)
```

This is why problems explicitly saying:

> "Modify the array in-place."

are giving you an important constraint.

They are usually telling you:

> **Don't create another array of size `n`.**

---

# 1.17 Common examples

| Pattern                          |         Typical Time |  Typical Extra Space |
| -------------------------------- | -------------------: | -------------------: |
| Access `nums[i]`                 |                 O(1) |                 O(1) |
| One array pass                   |                 O(n) |                 O(1) |
| Two sequential array passes      |                 O(n) |                 O(1) |
| Nested loops over `n`            |                O(n²) |                 O(1) |
| Binary Search                    |             O(log n) |       O(1) iterative |
| Create another array of size `n` |              depends |                 O(n) |
| Hash map storing `n` values      |              depends |                 O(n) |
| Sorting comparison-based array   | typically O(n log n) | depends on algorithm |

---

# 1.18 How to analyze code in an interview

Don't immediately count every line.

Use this process:

### Step 1 — Identify the input size

```text
n = len(nums)
```

### Step 2 — Find the loops

Ask:

> How many times can this loop execute?

### Step 3 — Check whether loops are sequential or nested

Sequential:

```text
O(n) + O(n)
→ O(n)
```

Nested:

```text
O(n) × O(n)
→ O(n²)
```

### Step 4 — Look for operations that change the problem size

Especially:

```text
÷ 2
× 2
```

These often indicate:

```text
O(log n)
```

### Step 5 — Look for extra data structures

Ask:

> Am I creating an array, set, dictionary, stack, queue, etc. that grows with `n`?

If yes:

```text
Potentially O(n) auxiliary space
```

### Step 6 — Simplify

Drop:

* constants
* lower-order terms

Example:

```text
O(3n² + 5n + 10)
→ O(n²)
```

---

# 1.19 Quick mental cheat sheet

When you see:

```text
One operation
→ O(1)

One complete loop
→ O(n)

Two complete loops sequentially
→ O(n)

Nested loop
→ O(n²)

Three nested loops
→ O(n³)

Problem repeatedly divided by 2
→ O(log n)

Sort
→ Usually O(n log n)

Extra array/hashmap/set containing n elements
→ O(n) space

Only a few variables
→ O(1) auxiliary space
```

---

# 1.20 The interview answer format

When asked to analyze your solution, answer clearly:

> **Time complexity:** `O(n)` because I traverse the array once.

> **Auxiliary space:** `O(1)` because I only use a constant number of variables and don't create additional data structures that grow with the input.

For a nested-loop solution:

> **Time complexity:** `O(n²)` because the inner loop can execute `n` times for each of the `n` outer-loop iterations.

> **Auxiliary space:** `O(1)` because no additional memory grows with the input.

---

# 1.21 The deeper principle

Don't memorize:

> "Two loops = O(n)."

Instead ask:

> **How many times does the fundamental operation execute as `n` grows?**

And don't memorize:

> "Nested loop = O(n²)."

Ask:

> **Does the inner loop actually execute `n` times for every outer iteration?**

The code determines the complexity.

---

# 1.22 Your DSA reasoning habit

For every problem you solve, finish by asking yourself these four questions:

```text
1. What is my input size?

2. How many times can my main operation execute?

3. What additional memory grows with the input?

4. Can I improve either the time or auxiliary space?
```

Then state:

```text
Time:  O(?)
Space: O(?)
```

This should become automatic.

### Lifetime mental model

```text
INPUT SIZE
    ↓
How much work grows with input?
    ↓
TIME COMPLEXITY

INPUT SIZE
    ↓
How much EXTRA memory grows with input?
    ↓
AUXILIARY SPACE
```

**Time asks:**

> "How much work?"

**Space asks:**

> "How much memory?"

**Auxiliary space asks:**

> "How much additional memory does my algorithm use?"


