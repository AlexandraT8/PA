def cena_po_zlave(cena, zlava_percenta):
    vysledok = cena - (cena * zlava_percenta / 100)
    return vysledok
def main():
    cena = float(input("Zadaj cenu: "))
    zlava_percenta = int(input("Zadaj zlavu: "))
    nova_cena = cena_po_zlave(cena,zlava_percenta)
    print(f"Cena po zlave je: {nova_cena} EUR")

if __name__ == "__main__":
    main()
