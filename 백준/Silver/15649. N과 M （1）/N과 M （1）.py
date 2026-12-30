import sys
from itertools import permutations

input = sys.stdin.readline
n, m = map(int, input().split())

# 중복 없이 m개 고르는 수열
for p in permutations(range(1, n+1), m):
    print(*p)