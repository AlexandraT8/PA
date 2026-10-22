# Zadanie: načitajte dve realne čisla a typ operacie, + - * / (Kalkulačka) na vystupe vypiš vysledok operacie

a = float(input("1. Čislo: "))
b = float(input("2. Čislo: "))
c = input("Operacia (+, -, /, *): ")

if c == "+":
    print("Vysledok: ", a+b)
elif c == "-":
    print("Vysledok: ", a-b)
elif c == "*":
    print("Vysledok: ", a*b)
elif c == "/":
    if b == 0:
        print("Chyba")
    else:
        print("Vysledok: ", a/b)
else:
    print("Zle veci!!")

