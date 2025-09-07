"""
Created on Wed Sep 07 2025

@author: MD Abdullah Toufiq
Course: AI Lab
Task: DFS traversal of friendship graph
File: 0432320005101041_df_friends.py
"""

from collections import deque

Graph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['E'],
    'D': [],
    'E': []
}

def dfs(graph, node):
    """
    Perform DFS traversal on a graph starting from 'node'
    Uses an explicit stack for exploration
    """
    visited = set()
    stack = deque([node])
    
    while stack:
        s = stack.pop()
        if s not in visited:
            print(s, end=" ")
            visited.add(s)
            for n in reversed(graph[s]):
                if n not in visited:
                    stack.append(n)


print("DFS Traversal starting from A:")
dfs(Graph, 'A')

print("\n\nBonus")
start_student = input("Enter a student name to start DFS: ").strip()
if start_student in Graph:
    print(f"DFS Traversal starting from {start_student}:")
    dfs(Graph, start_student)
else:
    print("Student not found in the graph.")

