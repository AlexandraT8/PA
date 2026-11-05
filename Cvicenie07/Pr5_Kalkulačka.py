# Kalkulačka: +,-,*,/ Pouzitie funkcii, aj funkcie main
def scitanie(a, b):
    return a+b

def odcitanie(a, b):
    return a-b

def nasobenie(a, b):
    return a*b

def delenie(a, b):
    if b == 0:
        print("Chyba: delenie nulou")
        return None
    return a/b

def main():
    cislo1 = float(input(f"Zadajte prvé číslo: "))
    znak = input(f"Zadajte typ operácie (+, -, *, /): ")
    cislo2 = float(input(f"Zadajte druhé číslo: "))

    if znak == "+":
        print(f"Výsledok: {cislo1} {znak} {cislo2} = {scitanie(cislo1, cislo2)}")
    elif znak == "-":
        print(f"Výsledok: {cislo1} {znak} {cislo2} = {odcitanie(cislo1, cislo2)}")
    elif znak == "*":
        print(f"Výsledok: {cislo1} {znak} {cislo2} = {nasobenie(cislo1, cislo2)}")
    elif znak == "/":
        print(f"Výsledok: {cislo1} {znak} {cislo2} = {delenie(cislo1, cislo2)}")
    else:
        print(f"Chyba: {znak}")

if __name__ == "__main__":
    main()

