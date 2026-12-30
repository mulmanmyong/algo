n = int(input())

for _ in range(n):
    PS = list(input())
    stack = []
    is_vps = True
    
    for p in PS:
        # 여는 괄호가 있으면 스택에 추가
        if p == '(':
            stack.append(p)
        # 닫는 괄호가 있으면 스택에서 제거
        elif p == ')':
            # 단, 스택이 비어있지 않을 경우
            if stack:
                stack.pop()
            # 비어있는데 닫으면 이미 어긋난 것
            else:
                is_vps = False
                break

    if is_vps and not stack:
        print("YES")
    else:
        print("NO")