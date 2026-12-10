
for i in range(1, 4):
    imie = input()
    punkty = int(input())
    def ocena(punkty):
        if punkty < 55:
            return 2
        if punkty < 70:
            return 3
        if punkty < 90:
            return 4
        return 5
    print(f"{imie}: {ocena(punkty)}")


