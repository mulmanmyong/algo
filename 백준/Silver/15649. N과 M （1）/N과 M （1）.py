import sys
from itertools import permutations

input = sys.stdin.readline
n, m = map(int, input().split())

# 중복 없이 m개 고르는 수열
# 백트래킹으로 풀어보기
visited = [False] * (n+1)
arr = []

def dfs(depth):
    if depth == m:
        print(*arr)
        return
        
    for i in range(1, n+1):
        # 방문했으면
        if visited[i]:
            continue
          
        visited[i] = True
        arr.append(i)
        
        dfs(depth+1)
        
        arr.pop()
        visited[i] = False
        
dfs(0)