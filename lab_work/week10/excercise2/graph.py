# Part A
# The graph has 8 vertices and 9 edges
# Direct neighbors of A are B, C and D
# There is a cycle between B, F and E

# Part B

graph = {
    "A": ["B", "C", "D"],
    "B": ["A", "F", "E"],
    "C": ["A", "H"],
    "D": ["A", "G"],
    "E": ["F", "B"],
    "F": ["B", "E", "H"],
    "G": ["H", "D"],
    "H": ["C", "F", "G"]
}

def bfs(graph, start):
    queue = []
    visited = []
    queue.append(start)
    visited.append(start)

    while queue:
        current = queue.pop(0)
        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.append(neighbor)
                queue.append(neighbor)
    return visited

def dfs(graph, start):
    stack = []
    visited = []
    stack.append(start)

    while stack:
        current = stack.pop()
        if current not in visited:
            visited.append(current)
            for neighbor in graph[current]:
                if neighbor not in visited:
                    stack.append(neighbor)
    return visited


print(bfs(graph, "A"))
print(dfs(graph, "A"))
