# Zadanie: Vytvorte program, ktory nacita 2 cele cisla a urci
# ktore z nich je vacsie

a = int(input("Zadaj prve čislo: "))
b = int(input("Zadaj druhe čislo: "))

if a>b:
    print("Prve cislo je vacsie ako druhe.")
elif b>a:
    print("Druhe cislo je vacsie ako prve.")
else:
    print("Cisla sa rovnaju")