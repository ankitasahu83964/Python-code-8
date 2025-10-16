
N = int(input())
for _ in range(N):
    a, b = map(int, input().split()) 
    last_digit = pow(a, b, 10)
    print(last_digit)