AN, BN = map(int, input().split())

# 하나의 배열에 한번에 입력받기
array = []

# 백준 입력은 한줄씩 들어오기에 아래 방식으로 받기
array += list(map(int, input().split()))
array += list(map(int, input().split()))

array.sort()

for i in array:
    print(i, end=" ")