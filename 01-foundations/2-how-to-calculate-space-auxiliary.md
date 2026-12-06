# Space Complexity & Auxiliary Space — How to Calculate

## 1. The basic question

When calculating space, ask:

> **As the input size `n` grows, what memory used by my algorithm also grows?**

Do **not** count every variable as `O(n)`.

The important question is whether the memory **scales with the input**.

---

# 2. Step-by-step method

Use this process every time.

### Step 1 — Identify the input

Example:

```python
nums = [1, 2, 3, 4, 5]
```

Input size:

```text
n = 5
```

The input already exists before your algorithm starts.

So normally, when discussing **auxiliary space**, you don't count the input itself.

---

### Step 2 — List the additional memory you create

Look through your code for:

* Variables
* Arrays/lists
* Dictionaries/maps
* Sets
* Stacks
* Queues
* Objects
* Recursion calls
* Temporary copies
* Strings created during processing

Then ask:

> **Does this memory grow when `n` grows?**

---

### Step 3 — Classify each piece of memory

#### Constant-size memory

```python
x = 10
y = 20
max_value = nums[0]
```

No matter whether:

```text
n = 10
n = 1,000
n = 1,000,000
```

you still have a fixed number of variables.

Therefore:

```text
O(1)
```

---

#### Memory that grows with `n`

```python
result = []

for num in nums:
    result.append(num)
```

If:

```text
n = 10
→ result can contain 10 elements

n = 1000
→ result can contain 1000 elements
```

Therefore:

```text
O(n)
```

---

# 3. The most important distinction

### A loop does NOT automatically mean O(n) space.

Example:

```python
for num in nums:
    x = num * 2
```

The loop runs `n` times:

```text
Time = O(n)
```

But `x` is only one variable.

```text
Space = O(1)
```

So:

> **Time and space must be analyzed separately.**

A solution can be:

```text
Time:  O(n)
Space: O(1)
```

This is extremely common.

---

# 4. Arrays / Lists

### Example 1 — One new list

```python
result = []

for num in nums:
    result.append(num)
```

`result` can grow to `n` elements.

```text
Auxiliary Space = O(n)
```

---

### Example 2 — Fixed-size list

```python
temp = [0, 0, 0, 0, 0]
```

The size does not depend on `n`.

```text
Space = O(1)
```

Even though it contains multiple elements, the size is fixed.

---

### Example 3 — Copying an array

```python
copy = nums[:]
```

If `nums` contains `n` elements:

```text
copy → n elements
```

Therefore:

```text
Auxiliary Space = O(n)
```

---

# 5. Dictionary / HashMap

Example:

```python
counts = {}

for num in nums:
    counts[num] = counts.get(num, 0) + 1
```

In the worst case, every element could be different:

```text
nums = [1, 2, 3, 4, 5, ...]
```

Then the dictionary can contain `n` keys.

Therefore:

```text
Auxiliary Space = O(n)
```

### Important

A dictionary is not automatically `O(n)`.

Ask:

> **How many entries can it contain as `n` grows?**

If at most 10 entries:

```text
O(1)
```

If potentially `n` entries:

```text
O(n)
```

---

# 6. Set

Same reasoning.

```python
seen = set()

for num in nums:
    seen.add(num)
```

Worst case:

```text
n distinct values
```

Therefore:

```text
Auxiliary Space = O(n)
```

---

# 7. Two pointers

Example:

```python
left = 0
right = len(nums) - 1

while left < right:
    ...
```

You have only:

```text
left
right
```

Two variables don't grow with `n`.

Therefore:

```text
Auxiliary Space = O(1)
```

Even if the loop runs one million times, the number of variables remains constant.

---

# 8. In-place array modification

Example:

```python
w = 0

for i in range(len(nums)):
    if nums[i] != 0:
        nums[w] = nums[i]
        w += 1
```

You modify the existing array.

You don't create another array.

Extra variables:

```text
w
i
```

Therefore:

```text
Auxiliary Space = O(1)
```

This is an **in-place** approach.

---

# 9. Recursion

Recursion is where people often forget about space.

Example:

```python
def countdown(n):
    if n == 0:
        return

    countdown(n - 1)
```

There are approximately `n` active function calls.

Each call occupies stack memory.

Therefore:

```text
Time = O(n)
Auxiliary Space = O(n)
```

### Important rule

> **Recursion depth contributes to auxiliary space.**

---

# 10. Recursion with constant depth

Example:

```python
def solve():
    helper()
```

If recursion doesn't grow with `n`, the stack depth is constant.

```text
Auxiliary Space = O(1)
```

The key question is:

> **How deep can the call stack become as `n` grows?**

---

# 11. Recursive Binary Search

A recursive binary search repeatedly divides the problem by 2.

Maximum recursion depth:

```text
log₂(n)
```

Therefore:

```text
Time = O(log n)
Auxiliary Space = O(log n)
```

Compare with iterative binary search:

```text
Time = O(log n)
Auxiliary Space = O(1)
```

Same time complexity, different auxiliary space.

---

# 12. Strings

Be careful with string creation.

Example:

```python
result = ""

for char in s:
    result += char
```

The final result can contain `n` characters.

Conceptually:

```text
Auxiliary Space = O(n)
```

But language-specific string implementation can affect the exact runtime behavior.

For interview-level reasoning, focus first on whether the created data grows with `n`.

---

# 13. Temporary variables

Example:

```python
temp = nums[i]
nums[i] = nums[j]
nums[j] = temp
```

Only one temporary value is created.

```text
Auxiliary Space = O(1)
```

Don't think:

> "I created a variable, therefore O(n)."

Instead:

> **Does the amount of memory represented by that variable grow with `n`?**

Here it doesn't.

---

# 14. Nested loops do NOT automatically mean O(n²) space

Example:

```python
for i in range(n):
    for j in range(n):
        x = i + j
```

Time:

```text
O(n²)
```

But memory:

```text
x
i
j
```

Only constant extra memory.

Therefore:

```text
Auxiliary Space = O(1)
```

Again:

> **Loop count determines time. Stored data determines space.**

---

# 15. Nested data structures

Example:

```python
matrix = []

for i in range(n):
    row = []

    for j in range(n):
        row.append(0)

    matrix.append(row)
```

You create:

```text
n rows × n elements
```

Therefore:

```text
Auxiliary Space = O(n²)
```

If it were:

```text
n × m
```

then:

```text
Auxiliary Space = O(n × m)
```

---

# 16. Space complexity of sorting

Be careful here.

Different sorting algorithms use different amounts of extra memory.

For example, some sorting algorithms can work in-place with approximately:

```text
O(1)
```

extra space, while others require:

```text
O(n)
```

additional memory.

So don't memorize:

> "Sorting = O(n) space."

Instead ask:

> **Which sorting algorithm am I using?**

Time and space depend on the implementation.

---

# 17. Input space vs Auxiliary space

Suppose:

```python
def solve(nums):
    ...
```

The array:

```text
nums → n elements
```

already exists.

If your algorithm only uses:

```python
left = 0
right = len(nums) - 1
```

then:

```text
Input space = O(n)
Auxiliary space = O(1)
```

This is why interviewers often specifically ask for **auxiliary space**.

They want to know:

> **How much additional memory does your algorithm require beyond the input?**

---

# 18. Output space

Sometimes the algorithm must return a new data structure.

Example:

```python
def double(nums):
    result = []

    for num in nums:
        result.append(num * 2)

    return result
```

The output itself requires:

```text
O(n)
```

memory.

Depending on the interview convention, you may distinguish:

```text
Output space = O(n)
Auxiliary space = O(1)
```

if the returned output is considered required output rather than temporary workspace.

Always clarify the convention if the distinction matters.

---

# 19. The practical interview checklist

When calculating auxiliary space, scan your code and ask:

### ① Did I create another array/list?

```text
Yes → How large can it become?
```

If it can contain `n` elements:

```text
O(n)
```

---

### ② Did I create a dictionary/map/set?

Ask:

```text
How many entries can it contain?
```

Potentially `n`:

```text
O(n)
```

Fixed number:

```text
O(1)
```

---

### ③ Did I use pointers/variables?

A fixed number of variables:

```text
O(1)
```

---

### ④ Did I use recursion?

Ask:

```text
How deep can the recursion go?
```

Depth `n`:

```text
O(n)
```

Depth `log n`:

```text
O(log n)
```

Constant depth:

```text
O(1)
```

---

### ⑤ Did I create a matrix or nested structure?

Ask:

```text
How many total elements can I store?
```

`n × n`:

```text
O(n²)
```

`n × m`:

```text
O(nm)
```

---

### ⑥ Am I modifying the input directly?

If yes, and you only use a few variables:

```text
Usually O(1) auxiliary space
```

---

# 20. Fast mental rules

```text
Few variables
        ↓
O(1)

Another array of size n
        ↓
O(n)

Dictionary with up to n entries
        ↓
O(n)

Set with up to n entries
        ↓
O(n)

Matrix n × n
        ↓
O(n²)

Recursion depth n
        ↓
O(n)

Recursion depth log n
        ↓
O(log n)

Modify input directly + few variables
        ↓
O(1)
```

---

# 21. The most important distinction

Memorize this mental model:

```text
TIME
│
└── How many times does my work execute?
    
SPACE
│
└── How much memory exists?

AUXILIARY SPACE
│
└── How much EXTRA memory does my algorithm create?
```

Then remember:

> **Loops primarily affect TIME.**

> **Data stored primarily affects SPACE.**

> **Recursion affects SPACE through the call stack.**

---

# 22. Example: Analyze a complete solution

```python
def move_zeroes(nums):
    w = 0

    for i in range(len(nums)):
        if nums[i] != 0:
            nums[w] = nums[i]
            w += 1
```

### Time

One pass through `n` elements:

```text
O(n)
```

### Extra memory

Only:

```text
w
i
```

No new array.

```text
O(1)
```

Therefore:

```text
Time:             O(n)
Auxiliary Space:  O(1)
```

---

# 23. Your 10-second complexity routine

After writing a solution, ask:

```text
TIME
1. How many times do I scan the input?
2. Are loops sequential or nested?
3. Does the problem size shrink/grow exponentially?

SPACE
1. Did I create a data structure?
2. How large can it become?
3. Did I use recursion?
4. How deep can the recursion become?
5. Am I modifying the input in-place?
```

Then conclude:

```text
Time: O(?)
Auxiliary Space: O(?)
```

### Lifetime rule

Don't memorize complexity from the **syntax** alone.

Understand the **growth of work and memory**.

```text
"How much work grows with n?"
        ↓
Time

"How much extra memory grows with n?"
        ↓
Auxiliary Space
```
