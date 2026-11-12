# vytvorit triedu obdlžnik ktora ma 2 premenne A,B (širka, vyška), 2x metody (obvod, obsah)
# vytvorit objekt a vypiše jeho obdah obvod

class Auto:
    def __init__(self, znacka, farba):  # konstruktor
        self.znacka = znacka
        self.farba = farba

    def jazdi(self):  # metoda objektu
        print(f"{self.znacka} v {self.farba} farbe prave jazdi")

auto1 = Auto("Škoda", "Fialova") # vytvorenie objektu
auto2 = Auto("ČOPER", "Ružova") # vytvorenie objektu

auto1.jazdi()   # volanie metody objektu
auto2.jazdi()   # volanie metody objektu