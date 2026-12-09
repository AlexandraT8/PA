def analyzuj_zoznam(zoznam):
    kladne = 0
    zaporne = 0
    nuly = 0
    novy_zoznam = []

    for x in zoznam:
        if x > 0:
            kladne = kladne + 1
            novy_zoznam.append(x)
        elif x < 0:
            zaporne = zaporne + 1
            novy_zoznam.append(-x)
        else:
            nuly = nuly + 1
            novy_zoznam.append(0)

    return kladne, zaporne, nuly, novy_zoznam

def main():
    N = int(input("Zadaj pocet cisel N: "))
    zoznam = []
    for i in range(N):
        cislo = int(input(f"Zadaj cislo {i + 1}: "))
        zoznam.append(cislo)

    kladne, zaporne, nuly, abs_zoznam = analyzuj_zoznam(zoznam)

    print(f"Pocet kladnych: {kladne}")
    print(f"Pocet zapornych: {zaporne}")
    print(f"Pocet nul: {nuly}")
    print(f"Novy zoznam: {abs_zoznam}")

if __name__ == "__main__":
    main()