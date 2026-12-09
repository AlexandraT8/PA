pocet = 0
sucet = 0

while True:
    cislo = int(input("Zadaj čislo: "))
    if cislo == 0:
        break
    pocet += 1
    sucet += cislo

print(f"Pocet je: {pocet}, Sucet je: {sucet}")
