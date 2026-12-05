s = input().strip()
n = len(s)
ans = 0

for length in range(2, n + 1, 2):
    half = length // 2
    for start in range(n - length + 1):
        sub = s[start : start + length]
        if sum(map(int, sub[:half])) == sum(map(int, sub[half:])):
            ans = length

print(ans)