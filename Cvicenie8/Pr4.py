class Auto:
    def __init__(self, znacka):  # konstruktor
        self.znacka = znacka

    def info(self):  # metoda objektu
        print(f"Značka", self.znacka)

    def spusti(self):
        print("Auto VRRRR....")
        self.info()


auto = Auto("ČOPER") # vytvorenie objektu
auto.spusti()   # volanie metody objektu
