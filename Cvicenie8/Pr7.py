class Auto:
    pocet_aut = 0  # premenna triedy

    def __init__(self, znacka):
        self.znacka = znacka
        Auto.pocet_aut += 1

    @classmethod # metoda triedy
    def kolko_aut(cls):
        print(f"Pocet aut: {cls.pocet_aut}")

    @classmethod  # pomocna metoda
    def staticka_metoda(cls):
        print("Static metoda")

Auto("Blesk")
Auto("Salli")
Auto.kolko_aut()