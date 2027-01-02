import sys

input = sys.stdin.readline

n, s = map(int, input().split())
arr = list(map(int, input().split()))

# 현재까지의 합
current_sum = 0
# 최소 길이
min_len = n + 1

left = 0
# for문으로 right를 키워가기
# 그 도중에 만족하는 값이 나오면 최소길이 업데이트를 하고 
# left를 하나씩 키우며 최소길이 갱신 확인
for right in range(n):
    # 현재까지의 합 확인
    current_sum += arr[right]
    
    # s 이상일 동안
    while current_sum >= s:
        # 최소길이가 어디인지 확인
        min_len = min(min_len, right-left+1)
        # left 포인터 옮길거니 current_sum에서 뻬기
        current_sum -= arr[left]
        left += 1
       
# min_len이 그대로면 0 그렇지 않으면 최소 길이 갱신된 것
print(0 if min_len == n + 1 else min_len)