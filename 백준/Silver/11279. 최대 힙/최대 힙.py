import sys
import heapq

input = sys.stdin.readline

n = int(input())

# 우선순위 큐(최소 힙에 음수로 넣어 최대 힙처럼 사용)로 가장 큰 값부터 꺼냄
# 자연수라면 삽입, 0이라면 가장 큰 값 출력하고 제거
pq = []
for _ in range(n):
    x = int(input())
    if x == 0:
        if pq:
            print(-heapq.heappop(pq))
        else:
            print(0)
    else:
        heapq.heappush(pq, -x)