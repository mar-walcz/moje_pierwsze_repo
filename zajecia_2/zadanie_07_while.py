print("Podaj nieujemną liczbę cakowitą:")
n = int(input())
licznik = 0
while licznik < n:
    b = 2 ** licznik
    licznik = licznik + 1
    if b == 1:
        print("python  0")
    else:
        print("python ", b)
