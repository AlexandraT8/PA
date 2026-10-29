# program ktory generuje nahodne čislo od 1 do 20
# uživateľ musi uhadnuť náhodne čislo. Ak ho neuhadne, pomocou vypisu urcit,
# ci musi zadať mensiu alebo vacsiu hodnotu. V pripade ak ho uhadne, sa nahodne cislo
# vypise na obrazovku a zaroven sa vypise pocet pokusov.


import random
nahodne_cislo = random.randint(1,20)
pokusy = 0


while True:
    zvolene_cislo = int(input("Zadajte čislo od 1 do 20: "))
    pokusy += 1
    if zvolene_cislo > nahodne_cislo:
        print("Nahodne cislo je mensie.")
    elif zvolene_cislo < nahodne_cislo:
        print("Nahodne cislo je vacsie.")
    else:
        print(f"Nahodne cislo je {nahodne_cislo} a pocet pokusov je {pokusy}")
        break








