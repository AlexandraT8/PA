def je_dospely(vek):
    if vek >=18:
        return True
    else:
        return False

def main():
    vek = int(input("Zadaj tvoj vek: "))
    vysledok = je_dospely(vek)
    print(f"Je tento človek dospely? {vysledok}")

if __name__ == "__main__":
    main()