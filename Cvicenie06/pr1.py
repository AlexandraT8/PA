# vypočet faktorialu 5! -> 5*4*3*2*1

a = int(input("Zadaj čislo: "))
faktorial = 1
for i in range (1, a+1):
    faktorial = faktorial * i

print(f"Faktorial čisla {a} je {faktorial}.")