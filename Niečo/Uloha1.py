def sucet_delitelnych(N):
    sucet = 0
    for i in range(1, N + 1):
        if i % 3 == 0 or i % 5 == 0:
            sucet = sucet + i
    return sucet


def main():
    N = int(input("Zadaj cele cislo N (N > 0): "))
    while N <= 0:
        N = int(input("Zadaj N vacsie ako 0: "))

    vysledok = sucet_delitelnych(N)
    print(f"Sucet je: {vysledok}")


if __name__ == "__main__":
    main()