#def nazov_funkcie(parametre):
    # telo funkcie
    # vysledok = 0
    # return vysledok

def pozdrav():
    print("DOBRE NE")

def scitaj(a,b):
    return a+b

def main():
    pozdrav()
    zapis_meno = input("Zadaj meno: ")
    pozdrav_meno(zapis_meno)
    x = int(input("Zadaj 1. čislo: "))
    y = int(input("Zadaj 2. čislo: "))
    vysledok = scitaj(x,y)
    print(f"Sucet {x} a {y} je {vysledok}.")


def pozdrav_meno(meno):
    print(f"Ahoj {meno}")

if __name__ == "__main__":
    main()

