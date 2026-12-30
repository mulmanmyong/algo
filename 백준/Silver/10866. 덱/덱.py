import sys
from collections import deque

input = sys.stdin.readline
dq = deque()

def push_front(x):
    dq.appendleft(x)
    
def push_back(x):
    dq.append(x)
    
def pop_front():
    if dq:
        print(dq.popleft())
    else:
        print(-1)
        
def pop_back():
    if dq:
        print(dq.pop())
    else:
        print(-1)
        
def size():
    print(len(dq))
    
def empty():
    print(0 if dq else 1)
        
def front():
    print(dq[0] if dq else -1)
    
def back():
    print(dq[-1] if dq else -1)

n = int(input())

for _ in range(n):
    cmd = input().split()
    op = cmd[0]

    if op == "push_front":
        push_front(int(cmd[1]))
    elif op == "push_back":
        push_back(int(cmd[1]))
    elif op == "pop_front":
        pop_front()
    elif op == "pop_back":
        pop_back()
    elif op == "size":
        size()
    elif op == "empty":
        empty()
    elif op == "front":
        front()
    elif op == "back":
        back()