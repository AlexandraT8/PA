from abc import ABC, abstractmethod

class Media(ABC):
    def __init__(self, nazov, rok):
        self.nazov = nazov
        self.rok = rok

    def info(self):
        print(f"Nazov: {self.nazov}, rok: {self.rok}")

    @abstractmethod
    def vypocitaj_poplatok(self, dni):
        pass

class Kniha(Media):
    def __init__(self, nazov, rok, autor):
        super().__init__(nazov, rok)
        self.autor = autor

    def vypocitaj_poplatok(self, dni):
        return dni * 0.2

class Casopis(Media):
    def __init__(self, nazov, rok, cislo):
        super().__init__(nazov, rok)
        self.cislo = cislo

    def vypocitaj_poplatok(self, dni):
        return dni*0.1

class DVD(Media):
    def __init__(self, nazov, rok, dlzka_min):
        super().__init__(nazov, rok)
        self.dlzka_min = dlzka_min

    def vypocitaj_poplatok(self, dni):
        if dni > 7:
            return dni * 0.3 + 2
        return dni * 0.3

class Kniznica:
    def __init__(self):
        self.zoznam = []

    def pridaj_media(self, media):
        self.zoznam.append(media)

    def vypis_media(self):
        for m in self.zoznam:
            m.info()

    def vypocitaj_celkovy_poplatok(self, dni):
        for m in self.zoznam:
            sucet = 0
            sucet = sucet + m.vypocitaj_poplatok(dni)
        return sucet

def main():
    k1 = Kniha("Kniha", 2020, "Autor")
    c1 = Casopis("Casopis", 2026, 1)
    d1 = DVD("DVD", 2018, 120)

    k = Kniznica()
    k.pridaj_media(k1)
    k.pridaj_media(c1)
    k.pridaj_media(d1)

    k.vypis_media()
    print("Poplatok za 5 dni:", round(k.vypocitaj_celkovy_poplatok(5), 2), "EUR")
    print("Poplatok za 10 dni:", round(k.vypocitaj_celkovy_poplatok(10), 2), "EUR")

if __name__ == "__main__":
    main()