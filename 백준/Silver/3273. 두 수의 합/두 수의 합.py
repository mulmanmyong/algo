import sys
input = sys.stdin.readline

n = int(input())
arr = list(map(int, input().split()))
x = int(input())

# 완탐하면 무조건 터질것
# 투포인터 형식으로 정렬해서 진행
arr.sort()
i, j = 0, n-1
count = 0
while i < j:
    plus = arr[i] + arr[j]
    # 합친게 x보다 작으면 j를 키움
    if plus < x:
        i += 1
    # 합친게 x보다 크면 i를 키움
    elif plus > x:
        j -= 1
    # 그게 아니라면 같다는 것이기 때문에 count를 증가
    else:
        count += 1
        i += 1
        j -= 1
        
print(count)