p = int(input())

for _ in range(p):
    arr = list(map(int, input().split()))  # list로 입력받음
    pushback = 0  # 물러난 걸음 수

    # 이중포문으로 나보다 앞에 있는 학생들 중 키가 큰 경우 카운트
    for me in range(1, len(arr)): # 내 키
        for other in range(1, me): # 내 앞에 서 있는 학생들 확인
            if arr[other] > arr[me]: # 앞사람이 나보다 크면 한 걸음 물러남
                pushback += 1

    print(arr[0], pushback)