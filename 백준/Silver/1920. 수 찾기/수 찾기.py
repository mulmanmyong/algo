import sys
input = sys.stdin.readline

# 정답지
n = int(input())
n_arr = set(map(int, input().split()))

# 문제지
m = int(input())
m_arr = list(map(int, input().split()))

for num in m_arr:
    if num in n_arr:
        print(1)
    else:
        print(0)