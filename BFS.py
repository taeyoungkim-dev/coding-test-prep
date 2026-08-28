from collections import defaultdict,deque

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

start_node = 1

q = deque([start_node])
visited = [False]*len(node_values)
path = []

while q:
    node = q.popleft()
    if not visited[node]:
        visited[node] = True
        path.append(node)
        q.extend(sorted(graph[node]))
        print(path) 