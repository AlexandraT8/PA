# program ktory načita počet požadovaných čisel, ktore postupne uživatel bude zadavať.
# Na vystupe sa vypise pocet parnych a pocet neparnych cisel.

a = int(input("Zadaj pocet: "))
par = 0
nep = 0

for i in range(a):
    b = int(input("Zadaj cislo: "))
    if b % 2 == 0:
        par = par +1
    else:
        nep = nep +1

print(f"Počet zadanych parnych čisel je {par}, a počet neparnych zadanych čisel je {nep} ")