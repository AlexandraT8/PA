def analyzuj_cislo(n):
    pocet = 0
    sucet = 0

    if n == 0:
        return 1, 0

    while n > 0:
        cif =n%10
        pocet+=1
        sucet+=cif
        n//= 10

    return pocet, sucet

def main():
    cislo = int(input("Zadaj cislo: "))
    pocet, sucet = analyzuj_cislo(cislo)
    print(f"Pocet cifier: {pocet}")
    print(f"Sucet cifier: {sucet}")


if __name__ == "__main__":
    main()
