# Array

## 1.1 What is an Array?

An **array** is a data structure used to store a collection of elements in an ordered sequence.

Conceptually:

```text
[10, 20, 30, 40, 50]
  0   1   2   3   4
```

Each element has an **index**.

Usually:

```text
first element  → index 0
second element → index 1
...
```

For an array of size `n`:

```text
indices → 0 ... n-1
```

---

# 1.2 Why do we use Arrays?

The biggest strength of an array is **fast access by index**.

If you know:

```text
index = 3
```

you can directly access:

```text
nums[3]
```

Typical access:

```text
O(1)
```

So arrays are useful when:

* Data has an order.
* You need index-based access.
* You frequently scan through elements.
* You need to store a sequence of values.
* Memory-efficient contiguous storage is useful.
* You need algorithms such as two pointers, sliding window, prefix sum, etc.

### Core idea

> **Array = ordered collection + fast index access.**

---

# 1.3 Where are Arrays Used in Real Life?

Arrays are everywhere in software.

### 1. Storing scores

```text
scores = [80, 92, 75, 88, 95]
```

### 2. Storing user records

Conceptually:

```text
users = [user1, user2, user3, ...]
```

### 3. Images

An image can be represented as a matrix/array of pixels.

```text
[
  [pixel, pixel, pixel],
  [pixel, pixel, pixel],
  [pixel, pixel, pixel]
]
```

For RGB images, each pixel contains color values.

### 4. Machine Learning

Datasets, tensors, embeddings, feature vectors, model weights, etc. are commonly represented using array-like structures.

For example:

```text
embedding =
[0.12, -0.42, 0.81, ...]
```

### 5. Databases / backend systems

Applications frequently process:

```text
users
products
transactions
messages
documents
embeddings
query results
```

as collections/arrays.

### 6. Algorithms

Arrays are one of the most common inputs in DSA.

Many techniques are built directly around arrays:

```text
Two Pointers
Sliding Window
Prefix Sum
Binary Search
Sorting
Kadane's Algorithm
Hashing
```

---

# 1.4 When Should I Think About Using an Array?

Think **Array** when:

```text
I have a collection of elements
+
I care about their order
+
I may need index-based access
```

Typical clues in a problem:

```text
"Given an array..."
"elements at index..."
"subarray..."
"contiguous..."
"sorted array..."
"rotate the array..."
"reverse the array..."
"modify in-place..."
```

If the problem talks heavily about:

```text
index
position
left/right
contiguous elements
subarray
```

an array is usually central to the solution.

---

# 1.5 Array Complexity

For a typical array:

| Operation                        | Complexity |
| -------------------------------- | ---------: |
| Access by index                  |       O(1) |
| Update by index                  |       O(1) |
| Search unsorted                  |       O(n) |
| Search sorted with Binary Search |   O(log n) |
| Insert at beginning/middle       |       O(n) |
| Delete at beginning/middle       |       O(n) |
| Traverse                         |       O(n) |

### Why?

Access:

```text
nums[5]
```

The location can be calculated directly.

Therefore:

```text
O(1)
```

But if you need to find a value:

```text
[10, 20, 30, 40, 50]
             ↑
          find 40
```

you may need to inspect several elements.

Therefore:

```text
O(n)
```

Insertion/deletion in the middle may require shifting elements.

Therefore:

```text
O(n)
```

---

# 1.6 Important: Static Array vs Dynamic Array

Conceptually, a traditional array has a fixed size.

A **dynamic array** can grow when necessary.

Python:

```python
nums = [10, 20, 30]
```

JavaScript:

```javascript
const nums = [10, 20, 30];
```

Both behave like dynamic arrays from the programmer's perspective.

Dynamic arrays generally provide:

```text
Access → O(1)
Append → O(1) amortized
```

But occasionally resizing requires:

```text
O(n)
```

This is why we say:

> **Appending to a dynamic array is O(1) amortized**, rather than always O(1).

---

# 1.7 Array Operations — Pseudocode

Before writing actual code, learn to express the logic in **pseudocode**.

Pseudocode describes the algorithm without worrying about programming-language syntax.

---

## A. Traverse an Array

### Goal

Visit every element.

### Pseudocode

```text
FOR each element in array
    process element
END FOR
```

### Python

```python
for num in nums:
    print(num)
```

### JavaScript

```javascript
for (const num of nums) {
    console.log(num);
}
```

---

# 1.8 Access an Element

### Goal

Get the element at index `i`.

### Pseudocode

```text
GET array[i]
```

### Python

```python
value = nums[i]
```

### JavaScript

```javascript
const value = nums[i];
```

Complexity:

```text
O(1)
```

---

# 1.9 Update an Element

### Goal

Change the element at index `i`.

### Pseudocode

```text
array[i] = newValue
```

### Python

```python
nums[i] = 100
```

### JavaScript

```javascript
nums[i] = 100;
```

Complexity:

```text
O(1)
```

---

# 1.10 Linear Search

### Goal

Find whether a target exists.

### Pseudocode

```text
FOR each index from 0 to n-1
    IF array[index] == target
        RETURN index
RETURN -1
```

### Python

```python
def linear_search(nums, target):
    for i in range(len(nums)):
        if nums[i] == target:
            return i

    return -1
```

### JavaScript

```javascript
function linearSearch(nums, target) {
    for (let i = 0; i < nums.length; i++) {
        if (nums[i] === target) {
            return i;
        }
    }

    return -1;
}
```

Complexity:

```text
Best case  → O(1)
Worst case → O(n)
Space      → O(1)
```

---

# 1.11 Find Maximum

### Goal

Find the largest element.

### Pseudocode

```text
SET maximum = first element

FOR each element
    IF element > maximum
        maximum = element

RETURN maximum
```

### Python

```python
def find_max(nums):
    maximum = nums[0]

    for num in nums:
        if num > maximum:
            maximum = num

    return maximum
```

### JavaScript

```javascript
function findMax(nums) {
    let maximum = nums[0];

    for (const num of nums) {
        if (num > maximum) {
            maximum = num;
        }
    }

    return maximum;
}
```

Complexity:

```text
Time  → O(n)
Space → O(1)
```

---

# 1.12 Find Minimum

### Pseudocode

```text
SET minimum = first element

FOR each element
    IF element < minimum
        minimum = element

RETURN minimum
```

### Python

```python
def find_min(nums):
    minimum = nums[0]

    for num in nums:
        if num < minimum:
            minimum = num

    return minimum
```

### JavaScript

```javascript
function findMin(nums) {
    let minimum = nums[0];

    for (const num of nums) {
        if (num < minimum) {
            minimum = num;
        }
    }

    return minimum;
}
```

---

# 1.13 Reverse an Array In-Place

This is an important array pattern.

Example:

```text
[1, 2, 3, 4, 5]

↓

[5, 4, 3, 2, 1]
```

### Idea

Use two pointers:

```text
left → beginning
right → end
```

Swap them and move inward.

### Pseudocode

```text
SET left = 0
SET right = n - 1

WHILE left < right
    SWAP array[left] and array[right]

    left++
    right--
END WHILE
```

### Python

```python
def reverse(nums):
    left = 0
    right = len(nums) - 1

    while left < right:
        nums[left], nums[right] = nums[right], nums[left]

        left += 1
        right -= 1
```

### JavaScript

```javascript
function reverse(nums) {
    let left = 0;
    let right = nums.length - 1;

    while (left < right) {
        [nums[left], nums[right]] = [nums[right], nums[left]];

        left++;
        right--;
    }
}
```

Complexity:

```text
Time  → O(n)
Space → O(1)
```

### Recognition trigger

> **Need to modify an array from both ends?**

Think:

```text
Two Pointers
```

---

# 1.14 Insert an Element

Suppose:

```text
[10, 20, 30, 40]
```

Insert `15` at index `1`:

```text
[10, 15, 20, 30, 40]
```

Elements after the insertion position must shift.

### Pseudocode

```text
FOR i from end toward insertion position
    move array[i] one position right

PUT new value at insertion position
```

Typical complexity:

```text
O(n)
```

---

# 1.15 Delete an Element

Suppose:

```text
[10, 20, 30, 40]
```

Delete `20`:

```text
[10, 30, 40]
```

Elements after it shift left.

### Pseudocode

```text
FOR i from deletion position to n-2
    array[i] = array[i + 1]

REDUCE array size
```

Typical complexity:

```text
O(n)
```

---

# 1.16 In-Place Array Problems

When a problem says:

> **"Modify the array in-place."**

Think:

```text
DO NOT create another array of size n
```

Try to use:

```text
Pointers
Indices
Swapping
Write positions
```

Examples you've already solved:

```text
Move Zeroes
Remove Element
```

Your mental question should be:

> **"Can I rearrange or overwrite the existing array instead of creating another one?"**

---

# 1.17 Important Array Patterns

You will encounter these repeatedly in DSA.

### 1. Traversal

```text
Visit every element
→ O(n)
```

### 2. Two Pointers

```text
left / right
slow / fast
read / write
```

Used for:

```text
In-place modification
Sorted arrays
Pair problems
Partitioning
Removing elements
```

### 3. Sliding Window

Used for:

```text
Contiguous subarray
Longest/shortest window
Maximum/minimum window
```

### 4. Prefix Sum

Used when you repeatedly need:

```text
Sum of a range
Subarray sums
Cumulative information
```

### 5. Binary Search

Used when:

```text
Array is sorted
```

or the problem has a searchable monotonic property.

### 6. Hashing

Used when you need:

```text
Fast lookup
Frequency counting
Duplicate detection
```

### 7. Sorting

Sometimes sorting simplifies:

```text
Searching
Pair problems
Intervals
Duplicates
Ordering
```

---

# 1.18 Array Problem Recognition

When you see:

### "Find an element"

Think:

```text
Linear Search
```

If sorted:

```text
Binary Search
```

---

### "Remove elements in-place"

Think:

```text
Two Pointers / Write Pointer
```

---

### "Move elements while maintaining order"

Think:

```text
Read pointer + Write pointer
```

---

### "Reverse"

Think:

```text
Two Pointers
```

---

### "Find maximum/minimum while scanning"

Think:

```text
Running maximum/minimum
```

---

### "Longest/shortest contiguous sequence"

Think:

```text
Sliding Window
```

---

### "Repeated range sums"

Think:

```text
Prefix Sum
```

---

### "Find duplicates / frequency"

Think:

```text
HashMap / HashSet
```

---

# 1.19 Array Mental Model

When you see an array problem, ask these questions **before coding**:

```text
1. Is the array sorted?

2. Do I need index-based access?

3. Do I need to preserve relative order?

4. Does the problem require in-place modification?

5. Can I use two pointers?

6. Is the problem about a contiguous subarray?
   → Sliding Window / Prefix Sum

7. Do I need fast lookup?
   → HashMap / HashSet

8. Can sorting simplify the problem?

9. What are the constraints?

10. What time and space complexity are expected?
```

---

# 1.20 Lifetime Array Mental Model

Don't think:

> "Array = a list of numbers."

Think:

```text
ARRAY
│
├── Ordered elements
│
├── Index-based access → O(1)
│
├── Search → O(n)
│
├── Insert/delete with shifting → O(n)
│
└── Excellent foundation for:
    ├── Two Pointers
    ├── Sliding Window
    ├── Prefix Sum
    ├── Binary Search
    ├── Sorting
    └── Hashing
```

### Core rule

> **When solving an array problem, first understand what the problem is asking you to do with the positions and relationships between elements.**

The array itself is usually not the difficult part.

The important question is:

> **What information can I maintain while scanning or manipulating those elements?**
