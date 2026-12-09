# Načítajte celé číslo N a vykreslite pravouhlý trojuholník so stranou dĺžky N.

def main():
    n = int(input("Zadaj dĺžku strany: "))
    if n <= 0:
        print("Zle zadana hodnota.")
        return

    for i in range(1, n + 1):
        print("* " * i)


if __name__ == "__main__":
    main()
