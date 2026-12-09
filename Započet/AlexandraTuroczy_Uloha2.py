# Načiťa N (počet cisel), načita N celych čisel do zoznamu, použite funkciu main, pomocou funkcie analyzuj_zoznam(zoznam) vrazi:počet kladnych, počet zapornych počet nul, novy zoznam, v ktorom su absolutne hodnoty povodnych prvkov

def analyzuj_zoznam(zoznam):
    kladne = 0
    zaporne = 0
    nulky = 0
    novy_zoznam = []

    for x in zoznam:
        if x > 0:
            kladne = kladne+1
            novy_zoznam.append(x)
        elif x < 0:
            zaporne = zaporne+1
            novy_zoznam.append(-x)
        else:
            nulky = nulky+1
            novy_zoznam.append(0)

    return kladne, zaporne, nulky, novy_zoznam

def main():
    n = int(input("Zadaj pocet cisel: "))
    zoznam = []
    for i in range(n):
        a = int(input(f"Zadaj cislo {i + 1}: "))
        zoznam.append(a)

    kladne, zaporne, nulky, abs_zoznam = analyzuj_zoznam(zoznam)
    print(f"Pocet kladnych cisel je: {kladne}")
    print(f"Pocet zapornych cisel je: {zaporne}")
    print(f"Pocet 0 je: {nulky}")
    print(f"N_Zoznam: {abs_zoznam}")

if __name__ == "__main__":
    main()


