# vytvorit triedu obdlžnik ktora ma 2 premenne A,B (širka, vyška), 2x metody (obvod, obsah)
# vytvorit objekt a vypiše jeho obdah obvod

class Obdlznik:
    def __init__(self, sirka, vyska):  # konstruktor
        self.sirka = sirka
        self.vyska = vyska

    def obvod(self):  # metoda objektu
        return 2*(self.sirka + self.vyska)
        
    def obsah(self):  # metoda objektu
        return (self.sirka * self.vyska)


obdlznik = Obdlznik(5, 8) # vytvorenie objektu obdlznik
print(f"{obdlznik.obsah()}")
print(f"{obdlznik.obvod()}")

