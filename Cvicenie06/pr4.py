# pouzivatel ma 3 pokusy na spravny PIN.
# Po prihlaseni sa dostane do nasledovneho menu: zostatok, vklad, koniec.
# Zamedziť vyber nad zostatok.
# Po kazdej operacii zobrazi menu

PIN = "8888"
pokusy = 3
zostatok =888 100.0

# overenie pinu

while pokusy > 0:
    zadany_pin = input("Zadajte PIN: ")
    if zadany_pin == PIN:
        print("Prihlasenie uspesne.")
        break
    pokusy -= 1
    print(f"Nespravny PIN. Zostava {pokusy} pokusov.")

if pokusy == 0:
    print("Karta BLOCKED.")
else:
    while True:
        print("\n ---- MENU ----")
        print("1/ Zostatok")
        print("2/ Vklad")
        print("3/ Vyber")
        print("4/ Koniec")
        volba = input("Zadajte moznosti: ")

        if volba == "1":
            print(f"Aktualny zostatok: {zostatok:.2f} EUR")
        elif volba == "2":
            suma = float(input("Suma na vklad: "))
            if suma > 0:
                zostatok += suma # zostatok = zostatok + suma
                print(f"Vlozene: {suma:.2f} EUR. Novy zostatok: {zostatok:.2f} EUR.")
            else:
                print("Suma musi byt kladna.")
        elif volba == "3":
            suma = float(input("Suma na vyber: "))
            if suma <= 0:
                print("Suma musi byt kladna.")
            elif suma > zostatok:
                print("Nedostatok prostriedkov.")
            else:
                zostatok -= suma
                print(f"Vybrane: {suma:.2f} EUR. Novyy zostatok: {zostatok:.2f} EUR.")

        elif volba == "4":
            print("Ukoncenie")
            break
        else:
            print("Zadana neplatna operacia")

