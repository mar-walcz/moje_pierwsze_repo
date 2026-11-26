n = int(input())
for i in range(1, n):
    a = i % 2
    b = n % 2
    if a == 0:
        print(i)
if b == 0:
    print(n)
    