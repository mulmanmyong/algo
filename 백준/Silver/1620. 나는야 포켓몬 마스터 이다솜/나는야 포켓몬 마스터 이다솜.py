import sys
input = sys.stdin.readline

n, m = map(int, input().split())

# 도감 제작
dogam = {}
for i in range(1, n + 1):
    name = input().strip() # \n 제거
    dogam[name] = i # 이름으로 찾기
    dogam[str(i)] = name # 도감번호로 찾기

# 문제 맞추기
for _ in range(m):
    print(dogam[input().strip()])