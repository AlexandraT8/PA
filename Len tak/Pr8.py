def nacitaj_pole(n):
    pole = []
    for i in range(n):
        x = int(input(f"Zadaj cislo {i+1}: "))
        pole.append(x)
    return pole

def min(lst: list[int]) -> int:
    m = lst[0]
    for x in lst[1:]:
        if x < m:
            m = x
    return m

def spocitaj_nad_desat(zoznam):
    pocet = 0
    for x in zoznam:
        if x > 10:
            pocet += 1
    return pocet

def main():
    cisla = [4, 15, 8, 22, 10, 31]
    vysledok = spocitaj_nad_desat(cisla)
    print(f"Počet čisel nad 10 je: {vysledok}")

if __name__ == "__main__":
    main()
