def spocitaj_kladne(zoznam):
    sucet = 0
    for x in zoznam:
        if x >0:
            sucet += x
    return sucet

def main():
    moje_cisla = [-5, 10, 3, -2, 8]
    vysledok = spocitaj_kladne(moje_cisla)
    print(f"Vysledok: {vysledok} ")

if __name__ == "__main__":
    main()