from abc import ABC, abstractmethod      # knižnica


#vytvorenie triedy median v ktorej sa nachadzaju atributy nazov tzv. nazov jnihy či ine, a rok vydania dajme tomu
class Media(ABC):
    def __init__(self, nazov, rok):
        self.nazov = nazov
        self.rok = rok

    def info(self):
        return f"{self.nazov} ({self.rok})"

# Abstraktna metoda ktora vrati poplatok
    @abstractmethod
    def vypocitaj_poplatok(self, dni: int) -> float:
        pass

# vytvorenie triedy s nazvom kniha
class Kniha(Media):
    def __init__(self, nazov: str, rok: int, autor: str):
        super().__init__(nazov, rok)
        self.autor = autor

    def info(self):
        vystup = super().info() + f" | Autor: {self.autor}"
        return vystup

    def vypocitaj_poplatok(self, dni: int):
        return dni * 0.2

# vytvorenie triedy casopis
class Casopis(Media):
    def __init__(self, nazov: str, rok: int, vydanie: int):
        super().__init__(nazov, rok)
        self.vydanie = vydanie

    def info(self):
        vystup = super().info() + f" | Vydanie: {self.vydanie}"
        return vystup

    def vypocitaj_poplatok(self, dni: int) -> float:
        return dni * 0.1

# vytvorenie triedy DVD
class DVD(Media):
    def __init__(self, nazov: str, rok: int, dlzka_min: int):
        super().__init__(nazov, rok)
        self.dlzka_min = dlzka_min

    def vypocitaj_poplatok(self, dni):
        # zapocitanie pokuty po 7 dnoch
        if dni > 7:
            return dni * 0.3 + 2
        return dni * 0.3

# vytvorenie triedy kniznica, kt. sluzi ako zoznam a pracuje s mediom
class Kniznica:
    def __init__(self):
        self.zoznam = []

    def pridaj_media(self, media: Media):
        self.zoznam.append(media)
# vypis všetkych medii
    def vypis_media(self):
        print("-----------------------------------")
        print("Zoznam médií:")
        for i in range(len(self.zoznam)):
            print(f"Médium {i+1}: {self.zoznam[i].info()}")
# vypocet poplatkou
    def vypocitaj_poplatky(self, dni: int):
        print("-----------------------------------")
        print(f"Poplatky za {dni} dní pre:")
        for m in self.zoznam:
            poplatok = m.vypocitaj_poplatok(dni)
            print(f"{m.info()}: {poplatok}")

# funkcia main
def main():

    # vytvorenie zoznamu z triedy knižnica, vytvorenie jednotlivych medií, a ich priradenie do zoznamu
    zoznam = Kniznica()
    medium1 = Kniha("Harry Potter", 2010, "Harry")
    medium2 = Casopis("Hviezda", 2018, 88)
    medium3 = DVD("DVD", 2008, 8)
    zoznam.pridaj_media(medium1)
    zoznam.pridaj_media(medium2)
    zoznam.pridaj_media(medium3)

    zoznam.vypis_media()
    dni = 5
    zoznam.vypocitaj_poplatky(dni)
    dni = 10
    zoznam.vypocitaj_poplatky(dni)

# zavolanie main
if __name__ == "__main__":
    main()


