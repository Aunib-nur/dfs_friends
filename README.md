# dfs_friends
# DFS Friendship Graph

This project implements **Depth-First Search (DFS)** to explore friendships in a class.  
Each student is represented as a **node**, and a friendship is represented as an **edge**.

---

## 🔹 Problem Statement
In a class, students have friendships.  
We represent friendships as a **graph**, where each student is a node and each friendship is an edge.  
We want to:
1. Implement DFS traversal (using a stack).
2. Start from a given student (default: `A`).
3. Print the order in which students are visited.
4. (Bonus) Allow the user to input any student’s name and print all friends reachable from that student.

---

## 🔹 Example Graph
```python
Graph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['E'],
    'D': [],
    'E': []
}
