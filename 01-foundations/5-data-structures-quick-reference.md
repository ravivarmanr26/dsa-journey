# 2. Data Structures — Quick Reference

## 2.1 What is a Data Structure?

A **data structure** is a way of organizing and storing data so that we can perform operations on that data efficiently.

Common operations:

```text
Create
Read / Access
Search
Update
Insert
Delete
```

Different data structures optimize different operations.

### Core idea

> **Choose a data structure based on the operations that need to be fast.**

Don't ask:

> "Which data structure is the best?"

Ask:

> **"What operation do I need to perform efficiently?"**

---

# 2.2 Why do we need Data Structures?

The same data can be stored in different ways, and the choice can drastically change performance.

Example:

If you need:

> "Check whether this value already exists."

An array may require:

```text
O(n)
```

A hash set can provide:

```text
O(1) average
```

So data structures are mainly about:

```text
Organize data
      ↓
Perform operations efficiently
      ↓
Control time / space trade-offs
```

---

# 2.3 Main Categories

Think about data structures at a high level:

```text
Data Structures
│
├── Linear
│   ├── Array
│   ├── Linked List
│   ├── Stack
│   └── Queue
│
├── Hash-based
│   ├── HashMap / Hash Table
│   └── HashSet
│
├── Tree-based
│   ├── Binary Tree
│   ├── Binary Search Tree
│   ├── Balanced BST
│   └── Heap
│
└── Graph
    └── Graph
```

There are many specialized structures, but these are the important foundations for DSA.

---

# 2.4 Array

### What?

A collection of elements stored in an ordered sequence, typically allowing direct access by index.

```text
[10, 20, 30, 40]
  0   1   2   3
```

### Main strength

Fast access by index:

```text
O(1)
```

### Think Array when:

* Order matters.
* You need index-based access.
* You need to scan elements.
* You need two-pointer/sliding-window techniques.
* The problem gives you an array directly.

### Trade-off

Insertion/deletion in the middle can require shifting:

```text
O(n)
```

---

# 2.5 Linked List

### What?

A sequence of nodes where each node stores data and a reference/pointer to another node.

```text
10 → 20 → 30 → 40
```

### Main strength

Efficient insertion/deletion when the relevant node/position is already known.

```text
O(1)
```

### Think Linked List when:

* Frequent insertion/deletion is important.
* Direct random access is not important.
* The problem explicitly involves nodes and pointers.

### Trade-off

Access/search requires traversal:

```text
O(n)
```

---

# 2.6 Stack

### What?

A structure that follows:

```text
LIFO
Last In → First Out
```

Example:

```text
   30 ← top
   20
   10
```

### Main operations

```text
push
pop
peek
```

Usually:

```text
O(1)
```

### Think Stack when:

* Last-added item should be processed first.
* Matching parentheses.
* Undo/redo.
* Function-call behavior.
* Backtracking.
* DFS-style problems.

### Mental trigger

> **"Last in, first out."**

---

# 2.7 Queue

### What?

A structure that follows:

```text
FIFO
First In → First Out
```

Example:

```text
Front                 Back
  ↓                     ↓
[10] → [20] → [30] → [40]
```

### Main operations

```text
enqueue
dequeue
peek
```

Usually:

```text
O(1)
```

### Think Queue when:

* Items should be processed in arrival order.
* Scheduling.
* BFS.
* Task processing.
* Producer/consumer systems.

### Mental trigger

> **"First in, first out."**

---

# 2.8 HashMap / Hash Table

### What?

Stores data as:

```text
key → value
```

Example:

```text
"name" → "Steve"
"age"  → 22
```

### Main strength

Fast lookup by key.

Average:

```text
O(1)
```

### Think HashMap when:

* You need fast lookup.
* You need frequency/counting.
* You need to remember something you've seen.
* You need key-value relationships.
* You want to reduce repeated searching.

### Common DSA patterns

```text
Frequency counting
Seen elements
Lookup table
Two Sum
Grouping
Caching
```

### Trade-off

Uses additional memory:

```text
O(n)
```

in the typical worst-size case.

---

# 2.9 HashSet

### What?

Stores **unique values**.

```text
{1, 2, 3, 4}
```

No key-value pair.

### Main strength

Fast membership checking.

Average:

```text
O(1)
```

### Think HashSet when:

> **"Have I seen this before?"**

Common uses:

```text
Duplicate detection
Membership checking
Unique elements
Visited tracking
```

---

# 2.10 Tree

### What?

A hierarchical data structure made of nodes.

```text
        A
       / \
      B   C
     / \
    D   E
```

Unlike arrays/linked lists, data is organized hierarchically.

### Think Tree when:

* Data has hierarchy.
* Parent/child relationships exist.
* Searching through hierarchical structures.
* File systems.
* DOM structures.
* Decision structures.

---

# 2.11 Binary Search Tree (BST)

### What?

A binary tree with an ordering property:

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

### Main purpose

Efficient ordered:

```text
Search
Insert
Delete
```

When balanced:

```text
O(log n)
```

### Think BST when:

* Data needs to remain ordered.
* You need searching plus ordering.
* You need predecessor/successor-type operations.

### Important

An unbalanced BST can degrade to:

```text
O(n)
```

---

# 2.12 Heap

### What?

A tree-based structure designed to efficiently access the minimum or maximum element.

Two common types:

```text
Min Heap → smallest at top
Max Heap → largest at top
```

### Main purpose

Efficient priority operations.

```text
Peek min/max → O(1)
Insert       → O(log n)
Delete min/max → O(log n)
```

### Think Heap when:

* You repeatedly need the smallest/largest element.
* Priority Queue.
* Top K problems.
* Scheduling.
* Running minimum/maximum.

### Mental trigger

> **"I repeatedly need the highest/lowest priority item."**

---

# 2.13 Graph

### What?

A collection of:

```text
Vertices / Nodes
+
Edges / Connections
```

Example:

```text
A ─── B
│     │
│     │
C ─── D
```

### Think Graph when:

The problem involves relationships or connections:

* Networks
* Roads
* Social connections
* Dependencies
* Routes
* Communication systems
* State transitions

Common algorithms:

```text
BFS
DFS
Dijkstra
Topological Sort
Union-Find
```

---

# 2.14 Quick Recognition Guide

When you see:

```text
Need index-based access
        ↓
ARRAY
```

```text
Need frequent node insertion/deletion
        ↓
LINKED LIST
```

```text
Last item should come out first
        ↓
STACK
```

```text
First item should come out first
        ↓
QUEUE
```

```text
Fast key → value lookup
        ↓
HASHMAP
```

```text
Fast "have I seen this?"
        ↓
HASHSET
```

```text
Hierarchical data
        ↓
TREE
```

```text
Ordered searching / insertion / deletion
        ↓
BST / BALANCED BST
```

```text
Repeated min/max / priority
        ↓
HEAP
```

```text
Relationships / connections / paths
        ↓
GRAPH
```

---

# 2.15 The Most Important Mental Model

Don't memorize:

> "Array is O(1), HashMap is O(1), Linked List is O(n)."

That is incomplete.

Instead ask:

> **"What operation am I trying to make efficient?"**

Then choose the structure.

```text
Need fast index access?
        → Array

Need fast key lookup?
        → HashMap

Need fast membership?
        → HashSet

Need LIFO?
        → Stack

Need FIFO?
        → Queue

Need cheap pointer-based insertion/deletion?
        → Linked List

Need ordered data?
        → Tree / BST

Need repeated min/max?
        → Heap

Need relationships and paths?
        → Graph
```

### Lifetime rule

> **A data structure is a tool for making particular operations efficient.**

There is no universally "best" data structure.

The correct choice depends on:

```text
What data do I have?
        +
What operations do I need?
        +
Which operations must be fast?
        +
What time/space trade-off can I afford?
```

We will explore each structure individually later, including **how it works internally, implementation, operations, complexity, real-world usage, and DSA problem patterns.**
