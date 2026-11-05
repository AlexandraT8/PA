
# lokalna premenna
def pozdrav():
    meno = "Alexandra"  # lokalna premenna da sa použiť len v definovanej funkcii
    print("Ahoj: ", meno)

pozdrav()

# Globalna premenna
x = 10 # globalna premenna

def vypis():
    print("x je", x)

def zmen():
    global x
    x = 20

vypis()
zmen()
vypis()








