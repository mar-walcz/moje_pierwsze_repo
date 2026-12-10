imie_1 = input()
wynik_1 = int(input())

imie_2 = input()
wynik_2 = int(input())

imie_3 = input()
wynik_3 = int(input())

if wynik_1 <= 54:
    print(f"{imie_1}: 2")
else:
    if 54 <= wynik_1 <= 69:
        print(f"{imie_1}: 3")
    else:
        if 70 <= wynik_1 <= 89:
            print(f"{imie_1}: 4")
        else:
            print(f"{imie_1}: 5") 

if wynik_2 <= 54:
    print(f"{imie_2}: 2")
else:
    if 55 <= wynik_2 <= 69:
        print(f"{imie_2}: 3")
    else:
        if 70 <= wynik_2 <= 89:
            print(f"{imie_2}: 4")
        else:
            print(f"{imie_2}: 5") 

if wynik_3 <= 54:
    print(f"{imie_3}: 2")
else:
    if 55 <= wynik_3 <= 69:
        print(f"{imie_3}: 3")
    else:
        if 70 <= wynik_3 <= 89:
            print(f"{imie_3}: 4")
        else:
            print(f"{imie_3}: 5") 
