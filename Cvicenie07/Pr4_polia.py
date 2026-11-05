def nacitaj_pole(n):
    pole = []
    for i in range(n):
        x = int(input(f"Zadaj cislo {i+1}: "))
        pole.append(x)
    return pole

def vypis_pole(pole):
    print("Zadane cisla:", pole)

def main():
    n = int(input("Kolko cisel budeme zadavať?"))
    data = nacitaj_pole(n)
    vypis_pole(data)

if __name__ == "__main__":
    main()
