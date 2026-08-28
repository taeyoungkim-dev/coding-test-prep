from collections import defaultdict

graph = defaultdict(list)

edges = [
    (1, 2),
    (1, 3),
    (2, 4),
    (2, 5),
    (3, 6),
    (5, 6)
]

for u,v in edges:
    graph[u].append(v)
    graph[v].append(u)

node_values = [0, 10, 20, 30, 40, 50, 60]
visited = [False]*len(node_values)

start_node = 1

stack = [start_node]
path = []

while stack:
    node = stack.pop()
    if not visited[node]:
        visited[node] = True
        path.append(node)
        stack.extend(sorted(graph[node],reverse=True))
        print(path)
