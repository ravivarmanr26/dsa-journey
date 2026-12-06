# CRUD Operations & Complexity

CRUD means:

```text
C → Create / Insert
R → Read / Access / Search
U → Update
D → Delete
```

When analyzing a data structure, ask:

> **How much work is required to perform each operation as the size of the data `n` grows?**

---

# 1. Master Complexity Table

| Data Structure       | Create |   Read / Access |   Search |             Update |                      Insert |             Delete | Extra Space |
| -------------------- | -----: | --------------: | -------: | -----------------: | --------------------------: | -----------------: | ----------: |
| Array                |  O(n)* |   O(1) by index |     O(n) |      O(1) by index |                       O(n)* |              O(n)* |        O(n) |
| Dynamic Array / List |   O(n) |   O(1) by index |     O(n) |      O(1) by index |      O(1) amortized at end* |               O(n) |        O(n) |
| Linked List          |   O(n) |            O(n) |     O(n) | O(1) if node known | O(1) if position/node known | O(1) if node known |        O(n) |
| Stack                |   O(n) |        O(1) top |     O(n) |           O(1) top |                   O(1) push |           O(1) pop |        O(n) |
| Queue                |   O(n) | O(1) front/back |     O(n) |    O(1) front/back |                O(1) enqueue |       O(1) dequeue |        O(n) |
| Hash Table / HashMap |   O(n) | O(1) avg by key | O(1) avg |           O(1) avg |                    O(1) avg |           O(1) avg |        O(n) |
| Binary Search Tree   |   O(n) |            O(h) |     O(h) |               O(h) |                        O(h) |               O(h) |        O(n) |
| Balanced BST         |   O(n) |        O(log n) | O(log n) |           O(log n) |                    O(log n) |           O(log n) |        O(n) |
| Heap                 |   O(n) |    O(1) min/max |     O(n) |           O(log n) |                    O(log n) |           O(log n) |        O(n) |

`h` = height of the tree.

---

# 2. Very Important: Average vs Worst Case

When you see:

```text
O(1) average
```

that does **not** mean the operation is always O(1).

For example, HashMap:

```text
Search → O(1) average
```

but in a bad collision scenario:

```text
Worst case → O(n)
```

For interviews, always clarify whether you're giving:

```text
Average case
Worst case
Amortized case
```

---

# 3. Array

Imagine:

```text
[10, 20, 30, 40, 50]
  0   1   2   3   4
```

## Read by index

```python
nums[3]
```

The address can be calculated directly.

```text
Time → O(1)
```

### Mental trigger

> **Array + known index → O(1)**

---

## Search by value

```python
for num in nums:
    if num == target:
        ...
```

Worst case, you inspect every element.

```text
Time → O(n)
```

---

## Update by index

```python
nums[2] = 100
```

Direct access.

```text
Time → O(1)
```

---

## Insert

If you insert near the beginning:

```text
Before:
[10, 20, 30, 40]

Insert 5:

[5, 10, 20, 30, 40]
```

Existing elements must shift.

```text
Time → O(n)
```

Appending at the end of a dynamic array is usually:

```text
O(1) amortized
```

but occasional resizing can take `O(n)`.

---

## Delete

Deleting from the middle/beginning requires shifting elements.

```text
Time → O(n)
```

### Array mental model

```text
Known index
    ↓
O(1)

Find by value
    ↓
O(n)

Insert/delete while shifting
    ↓
O(n)
```

---

# 4. Linked List

Imagine:

```text
10 → 20 → 30 → 40 → None
```

Each node points to the next node.

## Access

To get the 30:

```text
head
 ↓
10
 ↓
20
 ↓
30
```

You must traverse.

```text
O(n)
```

---

## Search

Also requires traversal.

```text
O(n)
```

---

## Insert at head

```text
new → 10 → 20 → 30
```

Only a pointer/reference change.

```text
O(1)
```

---

## Delete known node

If you already have the necessary node/reference information:

```text
O(1)
```

But if you first need to **find** that node:

```text
Search → O(n)
Delete → O(1)
```

Overall:

```text
O(n)
```

### Linked-list mental model

```text
Access/search
    ↓
O(n)

Known position/node + pointer manipulation
    ↓
O(1)
```

---

# 5. Stack

Stack follows:

```text
LIFO
Last In, First Out
```

Example:

```text
Top
 ↓
30
20
10
```

Operations:

```text
push → O(1)
pop  → O(1)
peek → O(1)
```

Searching for an arbitrary value:

```text
O(n)
```

### Mental trigger

> **Stack operations happen at one end → usually O(1).**

---

# 6. Queue

Queue follows:

```text
FIFO
First In, First Out
```

Example:

```text
Front                 Back
 ↓                      ↓
10 → 20 → 30 → 40
```

Typical operations:

```text
enqueue → O(1)
dequeue → O(1)
peek    → O(1)
```

Searching for an arbitrary value:

```text
O(n)
```

### Mental trigger

> **Queue operations happen at the front/back → O(1)**

Assuming the queue is implemented appropriately.

---

# 7. HashMap / Hash Table

Example:

```text
{
    "apple": 10,
    "banana": 20,
    "orange": 30
}
```

The key is converted through a hash function to locate the bucket.

Typical operations:

```text
Insert → O(1) average
Search → O(1) average
Update → O(1) average
Delete → O(1) average
```

Worst case can be:

```text
O(n)
```

### Mental trigger

When you see:

> "Find whether something exists quickly."

Think:

```text
HashMap / Set
```

because you are often trading:

```text
More memory → Faster lookup
```

---

# 8. Set

A Set stores unique values.

Typical operations:

```text
Insert → O(1) average
Search → O(1) average
Delete → O(1) average
```

Worst case:

```text
O(n)
```

### Common DSA use

If the question says:

> "Have we seen this value before?"

A Set is often useful.

---

# 9. Binary Search Tree

A BST follows:

```text
left < root < right
```

Example:

```text
        8
       / \
      4   12
     / \  / \
    2  6 10 14
```

If the tree is reasonably balanced:

```text
Search → O(log n)
Insert → O(log n)
Delete → O(log n)
```

But an ordinary BST can become:

```text
8
 \
  10
    \
     12
       \
        14
```

Now it behaves like a linked list.

Worst case:

```text
O(n)
```

So:

```text
Balanced BST
→ O(log n)

Unbalanced BST
→ O(n) worst case
```

---

# 10. Balanced BST

Examples include structures such as:

```text
AVL Tree
Red-Black Tree
```

The tree maintains a bounded height.

Therefore:

```text
Search → O(log n)
Insert → O(log n)
Delete → O(log n)
Update → O(log n)*
```

`O(log n)` is the key complexity to remember.

---

# 11. Heap

A heap is commonly used for:

```text
Priority Queue
```

Min-heap:

```text
        1
       / \
      3   5
     / \
    7   9
```

The smallest element is at the root.

## Read minimum/maximum

```text
O(1)
```

## Insert

Add the element and restore heap property.

```text
O(log n)
```

## Delete min/max

Remove root and restore heap property.

```text
O(log n)
```

## Search arbitrary value

A heap does not provide efficient arbitrary search.

```text
O(n)
```

## Build heap

Building a heap from `n` elements can be:

```text
O(n)
```

This is a commonly tested interview fact.

---

# 12. Why these complexities happen

Don't memorize only the table.

Understand the structural reason.

## Array

```text
Memory:
[10][20][30][40][50]
```

Known index can be calculated directly.

```text
→ O(1) access
```

But inserting in the middle:

```text
[10][20][30][40]
     ↓
[10][X][20][30][40]
```

requires shifting.

```text
→ O(n)
```

---

## Linked List

```text
10 → 20 → 30 → 40
```

You cannot jump directly to node 30.

You follow links.

```text
→ O(n) access
```

But changing links can be immediate.

```text
10 → 20 → 40
     ↑
    remove 30
```

```text
→ O(1)
```

if the relevant node/reference is already known.

---

## HashMap

Hash function helps locate where the key should live.

```text
key
 ↓
hash function
 ↓
bucket
```

Therefore average lookup:

```text
→ O(1)
```

---

## BST

Each comparison eliminates roughly one part of the tree when balanced.

```text
n
↓
n/2
↓
n/4
↓
n/8
...
```

Therefore:

```text
→ O(log n)
```

---

## Heap

The heap property guarantees the extreme element is at the root.

But after insertion/deletion, the element may move through the tree height.

Tree height:

```text
O(log n)
```

Therefore:

```text
Insert/Delete → O(log n)
Peek → O(1)
```

---

# 13. CRUD vs Access vs Search

Be careful with terminology.

These are not always the same.

### Read / Access

> "Give me the value at index 5."

Array:

```text
O(1)
```

### Search

> "Find the value 50."

Array:

```text
O(n)
```

### Update

> "Change the value at index 5."

Array:

```text
O(1)
```

### Insert

> "Add a new element."

Complexity depends on **where** and on the data structure.

### Delete

> "Remove an element."

Again, complexity depends on the structure and location.

---

# 14. The most useful interview table

Memorize this smaller table first:

| Structure    |       Access |   Search |   Insert |   Delete |
| ------------ | -----------: | -------: | -------: | -------: |
| Array        |         O(1) |     O(n) |    O(n)* |    O(n)* |
| Linked List  |         O(n) |     O(n) |    O(1)* |    O(1)* |
| Stack        |     O(1) top |     O(n) |     O(1) |     O(1) |
| Queue        |    O(1) ends |     O(n) |     O(1) |     O(1) |
| HashMap      |     O(1) avg | O(1) avg | O(1) avg | O(1) avg |
| BST          |         O(h) |     O(h) |     O(h) |     O(h) |
| Balanced BST |     O(log n) | O(log n) | O(log n) | O(log n) |
| Heap         | O(1) min/max |     O(n) | O(log n) | O(log n) |

`*` depends on the exact operation/location.

---

# 15. The real DSA mental model

Instead of memorizing hundreds of complexities, ask:

### Array

> Can I jump directly to the location?

Yes:

```text
O(1)
```

Need to shift elements?

```text
O(n)
```

---

### Linked List

> Do I need to walk through nodes?

Yes:

```text
O(n)
```

Already have the node/reference and only need pointer changes?

```text
O(1)
```

---

### HashMap / Set

> Do I need fast lookup by key/value?

Usually:

```text
O(1) average
```

---

### Balanced Tree

> Do I repeatedly eliminate roughly half the search space?

```text
O(log n)
```

---

### Heap

> Do I only need the smallest/largest element efficiently?

```text
Peek → O(1)
Insert/Delete → O(log n)
```

---

# 16. How this helps you solve DSA problems

When you see a problem, don't immediately ask:

> "Which algorithm do I remember?"

Ask:

> **"What operation needs to be fast?"**

Example:

> "Find whether a duplicate exists."

Brute force:

```text
Compare every pair
→ O(n²)
```

Use a Set:

```text
Lookup average O(1)
n elements
→ O(n)
```

You're trading:

```text
O(n) extra space
```

for:

```text
O(n²) → O(n) time
```

This is one of the most important DSA trade-offs:

> **Time ↔ Space**

---

# 17. Your lifetime recognition cheat sheet

```text
Need random access by index?
        ↓
ARRAY
        ↓
Access O(1)


Need fast lookup?
        ↓
HASHMAP / SET
        ↓
Average O(1)


Need LIFO?
        ↓
STACK
        ↓
Push/Pop O(1)


Need FIFO?
        ↓
QUEUE
        ↓
Enqueue/Dequeue O(1)


Need sorted data + search/insert/delete?
        ↓
BALANCED BST
        ↓
O(log n)


Need repeatedly get min/max?
        ↓
HEAP
        ↓
Peek O(1)
Insert/Delete O(log n)


Need cheap insertion/deletion when node is known?
        ↓
LINKED LIST
        ↓
O(1)
```

# 18. One warning

Do **not** memorize the table without understanding the conditions.

For example:

```text
Linked List insertion = O(1)
```

is incomplete.

Correct:

> **Insertion is O(1) when the insertion position/node reference is already known.**

If you first need to traverse the list to find the position:

```text
Search → O(n)
Insertion → O(1)
Total → O(n)
```

Likewise:

```text
HashMap lookup = O(1)
```

really means:

> **O(1) average case, with O(n) worst case under standard collision assumptions.**

And:

```text
Array insertion = O(n)
```

is typically about insertion where elements need to shift; appending to a dynamic array is usually **O(1) amortized**.

The goal isn't to memorize isolated numbers.

The goal is to understand:

> **What structural property makes this operation cheap or expensive?**

That reasoning will let you reconstruct the complexity even if you forget the table during an interview.
