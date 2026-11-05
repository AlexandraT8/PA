# Program, ktory nacita N celych cisel do zoznamu a vypise sucet, minimum, maximum
# priemernu hodnotu (2 desatine miesta). Pouzite funkcii, vratane main.

def nacitaj_zoznam(n:int)->list[int]:
    data = []
    for i in range(n):
        data.append(int(input(f"{i+1}, cislo: ")))
    return data
def sucet(lst: list[int])->int:
    s=0
    for x in lst:
        s = s +x
    return s
def minimum(lst: list[int])->int:
    m = lst[0]
    for x in lst[1:]:
        if x<m:
            m = x
    return m
def maximum(lst: list[int])->int:
    m = lst[0]
    for x in lst[1:]:
        if x > m:
            m = x
    return m

def priemer(lst: list[int])->float:
    return sucet(lst)/len(lst)

def main():
    n = int(input("Zadajte pocet cisel: "))
    data = nacitaj_zoznam(n)
    print("Sucet: ", sucet(data))
    print("Min: ", minimum(data))
    print("Max: ", maximum(data))
    print("Priemer: ", f"{priemer(data):.2f}")


if __name__ == "__main__":
    main()