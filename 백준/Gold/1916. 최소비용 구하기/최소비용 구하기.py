import sys
import heapq

input = sys.stdin.readline

# 도시의 개수
n = int(input())
# 버스의 개수
m = int(input())

# 출발도시번호, 도착도시번호, 버스비용
# 인접리스트로 생성, 도시번호가 1부터기에 n+1까지 반복해서 진행하는 것임
bus_info = [[] for _ in range(n + 1)]
for _ in range(m):
    start_city, end_city, cost = map(int, input().split())
    bus_info[start_city].append((end_city, cost))

# 출발점, 도착점
start_point, end_point = map(int, input().split())

# 출발지에서 도착도시까지 가는 최소비용
# heapq 사용해서 다익스트라 형식으로 진행
# 현재비용과 현재 위치한 도시
pq = [(0, start_point)]

# 각 거리마다의 비용을 담을 배열
INF = int(1e18)
distance = [INF] * (n + 1)
# 시작점은 비용이 0
distance[start_point] = 0

# 다익스트라 시작
while pq:
    current_cost, current_city = heapq.heappop(pq)
    
    # 이미 기록된 최소비용보다 이번에 꺼낸 비용이 더 크면
    if distance[current_city] < current_cost:
        # 이미 더 좋은 경로로 처리됐으니 패스
        continue
            
    # 그렇지 않다면 연결된 다음 연결된 도시로 이동
    for next_city, next_cost in bus_info[current_city]:
        total_cost = current_cost + next_cost
        # 기존에 기록된 비용보다 더 작으면 갱신하고 힙에 추가
        if total_cost < distance[next_city]:
            distance[next_city] = total_cost
            heapq.heappush(pq, (total_cost, next_city))

# 도착점까지의 최소비용 출력
print(distance[end_point])