import sys

input = sys.stdin.readline

n = int(input())

# n*n
board = [list(map(int, input().split())) for _ in range(n)]

# 가장 왼쪽 위에서 가장 오른쪽 아래칸으로 갈 수 있는 경로의 수 구하기
'''
규칙:
1. 칸에 적혀있는 수 만큼 한번에 가야함
2. 반드시 오른쪽이나 아래쪽으로만 이동
'''

# 각 방향으로 점프를 뛸때마다 해당칸의 경우의 수를 추가하기
jump = [[0]*n for _ in range(n)]
# 맨처음은 1
jump[0][0] = 1

# 완전탐색 시작
for row in range(n):
    for col in range(n):
        # 칸에 0이 적혀있으면 피해야함. 루프에 갇힐수도
        if board[row][col] == 0:
            continue
        
        # 오른쪽으로 뛰기
        # 뛰었는데 범위안이어야함
        if col + board[row][col] < n:
            jump[row][col + board[row][col]] += jump[row][col]
        # 아래로 뛰기
        # 뛰었는데 범위안이어야함
        if row + board[row][col] < n:
            jump[row + board[row][col]][col] += jump[row][col]

print(jump[n-1][n-1])