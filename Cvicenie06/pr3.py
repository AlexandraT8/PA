# najmensi spolocny nasobok dvoch cisel
# zadame čislo a potom b a vypisať ich spoločny najmenši nasobok


a = int(input("Zadaj 1. čislo: "))
b = int(input("Zadaj 2. čislo: "))

vacsie = max(a,b)
while True:
    if vacsie % a == 0 and vacsie % b == 0:
        print(f"Najmensi spolocny nasobok cisel {a} a {b} je {vacsie}")
        break
    vacsie +=1