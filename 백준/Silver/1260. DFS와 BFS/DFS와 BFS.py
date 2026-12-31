import sys
from collections import deque

input = sys.stdin.readline

# 정점의 개수, 간선의 개수, 탐색 시작할 정점의 번호
n, m, v = map(int, input().split())

# 인접 리스트로 간선 연결 (양방향 그래프)
graph = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

# 작은 노드부터 진행하기 위해 정렬
for adj in graph:
    adj.sort()

visited = [False] * (n + 1)
dfs_ans = []
# dfs 함수
def dfs(node):
    visited[node] = True
    dfs_ans.append(node)

    for next in graph[node]:
        if not visited[next]:
            dfs(next)

bfs_ans = []
# bfs 함수
def bfs(node):
    # 방문배열 초기화
    visited = [False] * (n + 1)
    visited[node] = True
    queue = deque([node])

    while queue:
        current = queue.popleft()
        bfs_ans.append(current)

        for next in graph[current]:
            if not visited[next]:
                visited[next] = True
                queue.append(next)

# 함수동작
dfs(v)
bfs(v)

# 출력
print(*dfs_ans)
print(*bfs_ans)