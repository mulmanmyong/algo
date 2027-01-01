import sys
from collections import deque

input = sys.stdin.readline

# cursor를 통해서 위치를 조정하다보면 최대 개수가 늘어나서 시간초과가 날것임
# 그래서 2개의 deque로 커서위치 기준 글자들을 관리
left = deque(input().strip())
right = deque()
cmd_count = int(input())

for _ in range(cmd_count):
    cmd = input().split()
    # 왼쪽으로 한칸을 옮기기 때문에 왼쪽의 끝글자를 오른쪽의 젤 앞으로
    if cmd[0] == "L":
        if left:
            right.appendleft(left.pop())
    # 오른쪽으로 한칸을 옮기기 때문에 오른쪽의 제일 앞글자를 왼쪽의 젤 뒤로
    elif cmd[0] == "D":
        if right:
            left.append(right.popleft())
    # 왼쪽의 끝글자를 삭제해버림
    elif cmd[0] == "B":
        if left:
            left.pop()
    # 횐쪽의 끝에 넣으면 됨
    elif cmd[0] == "P":
        left.append(cmd[1])

print("".join(left) + "".join(right))