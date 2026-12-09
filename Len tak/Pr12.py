class Auto:
    def __init__(self, znacka, farba):
        self.znacka = znacka
        self.farba = farba

    def vypis_info(self):
        print(f"Auto značky {self.znacka} má {self.farba} farbu.")


# Vytvorenie objektov triedy Auto
auto1 = Auto("Škoda", "červenú")
auto2 = Auto("BMW", "modrú")

# Zavolanie metódy pre každý objekt
auto1.vypis_info()
auto2.vypis_info()

class Motor:
    def __init__(self, motor):
        self.motor = motor

    def vypis_info(self):
        print(f"Motor znacky {self.motor}.")

motor1 = Motor("AU")
motor1.vypis_info()
motor2 = Motor("BMW")
motor2.vypis_info()
