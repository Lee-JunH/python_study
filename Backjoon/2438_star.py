"""
Baekjoon_2438 - 별 찍기1 - B5

문제
- 첫째 줄에는 별 1개, 둘째 줄에는 별 2개, N번째 줄에는 별 N개를 찍는 문제

풀이
- 반복문으로 별 찍기
"""

N = int(input())

for i in range(1, N+1):
    for j in range(i):
        print("*", end="")
    print()

"""
for i in range(1, N+1):
    print("*" * i)  // 편리하게 가능
"""