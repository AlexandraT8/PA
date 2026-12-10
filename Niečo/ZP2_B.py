from abc import ABC, abstractmethod

class Tvar(ABC):
    def __init__(self, nazov):
        self.nazov = nazov

    def info(self):
        print("Tvar:", self.nazov)

    @abstractmethod
    def obsah(self):
        pass

    @abstractmethod
    def obvod(self):
        pass

class Obdlznik(Tvar):
    def __init__(self, nazov, a, b):
        super().__init__(nazov)
        self.a = a
        self.b = b

    def obsah(self):
        return self.a * self.b

    def obvod(self):
        return 2 * (self.a + self.b)

class Kruh(Tvar):
    def __init__(self, nazov, r):
        super().__init__(nazov)
        self.r = r

    def obsah(self):
        return 3.14 * self.r * self.r

    def obvod(self):
        return 2 * 3.14 * self.r

class Trojuholnik(Tvar):
    def __init__(self, nazov, a, b, c):
        super().__init__(nazov)
        self.a = a
        self.b = b
        self.c = c

    def obvod(self):
        return self.a + self.b + self.c

    def obsah(self):
        s = (self.a + self.b + self.c) / 2
        return (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5

class Kreslenie:
    def __init__(self):
        self.tvary = []

    def pridaj_tvar(self, tvar):
        self.tvary.append(tvar)

    def vypis_vsetky(self):
        for tvar in self.tvary:
            tvar.info()
            print(f"Obsah: {tvar.obsah():.2f}, obvod: {tvar.obvod():.2f}")

    def najdi_najvacsi_podla_obsahu(self):
        najvacsi = self.tvary[0]
        for tvar in self.tvary:
            if tvar.obsah() > najvacsi.obsah():
                najvacsi = tvar
        return najvacsi

def main():
    o1 = Obdlznik("Obdlznik", 4, 5)
    k1 = Kruh("Kruh", 3)
    t1 = Trojuholnik("Trojuholnik", 3, 4, 5)

    kr = Kreslenie()
    kr.pridaj_tvar(o1)
    kr.pridaj_tvar(k1)
    kr.pridaj_tvar(t1)

    kr.vypis_vsetky()

    naj = kr.najdi_najvacsi_podla_obsahu()
    print("Najvacsi tvar:")
    naj.info()
    print("Obsah:", round(naj.obsah(), 2))

if __name__ == "__main__":
    main()