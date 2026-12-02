# 1월부터 12월까지 각 달의 마지막 날을 저장한 리스트
# 찬우가 윤년에 태어났으니 윤년 기준
# 월 번호와 태어난 달 매칭
last_day = [0, 31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

t = int(input())

# 테스트 케이스 개수만큼 반복
for _ in range(t):
    # 0부터 9까지 아이디 등장여부 입력 받음, 1이면 등장 0이면 노등장
    used_digits = list(map(int, input().split()))
    
    # 아이디에 있어서 생일에 못 쓰는 숫자
    ban = {str(i) for i in range(10) if used_digits[i] == 1}
    
    # 가능한 생일 후보의 개수를 저장할 변수
    count = 0
    
    # 1월부터 12월까지 모든 달을 순회
    for month in range(1, 13):
        # 해당 달의 1일부터 마지막 날까지 순회
        for day in range(1, last_day[month] + 1):
            # 월과 일을 문자열로 변환해 하나로 합침
            date_str = str(month) + str(day)
            
            # ban에 있는지 확인
            if not any(ch in ban for ch in date_str):
                count += 1
                
    print(count)