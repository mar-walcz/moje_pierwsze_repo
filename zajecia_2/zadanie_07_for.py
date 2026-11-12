print("Podaj nieujemną liczbę cakowitą:")
n = int(input())
for i in range(n):
    b = 2 ** i
    if b == 1:
        print("python  0")
    else:
        print("python ", b)
