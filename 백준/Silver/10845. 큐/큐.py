import sys
from collections import deque

input = sys.stdin.readline
q = deque()

def push(x):
    q.append(x)

def pop():
    if q:
        print(q.popleft())   # 앞쪽에서 꺼내면서 바로 출력
    else:
        print(-1)

def size():
    print(len(q))

def empty():
    print(0 if q else 1)

def front():
    print(q[0] if q else -1)

def back():
    print(q[-1] if q else -1)

n = int(input())

for _ in range(n):
    cmd = input().split()
    op = cmd[0]

    if op == "push":
        push(int(cmd[1]))
    elif op == "pop":
        pop()
    elif op == "size":
        size()
    elif op == "empty":
        empty()
    elif op == "front":
        front()
    elif op == "back":
        back()