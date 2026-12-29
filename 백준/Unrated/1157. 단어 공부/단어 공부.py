word = input().upper()
unique = list(set(word)) # 유니크한 워드 추출

word_count = []
for w in unique:
    cnt = word.count(w)
    word_count.append(cnt) # 각 워드의 개수 추가
    
# 제일 큰 수의 개수 count
# 근데 이게 1보다 크면?
if word_count.count(max(word_count)) > 1:
    print("?")
# 그렇지 않다면?
else:
    index = word_count.index(max(word_count))
    print(unique[index])
