n = int(input())

# 어차피 n 작으니깐 666부터 완탐
count = 1
num = 666

while count < n:
    num += 1
    # 숫자를 문자열로 변환한 뒤 "666"이 포함되어 있는지 확인
    if "666" in str(num):
        count += 1

print(num)