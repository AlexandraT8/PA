def main():
    sirka = int(input("Zadaj sirku: "))
    vyska = int(input("Zadaj vysku: "))

    print("Plny obdlznik:")
    for i in range(vyska):
        for j in range(sirka):
            print("*", end="")
        print()

    print("Duty obdlznik:")
    for i in range(vyska):
        for j in range(sirka):
            if i == 0 or i == vyska - 1 or j == 0 or j == sirka - 1:
                print("*", end="")
            else:
                print(" ", end="")
        print()

if __name__ == "__main__":
    main()