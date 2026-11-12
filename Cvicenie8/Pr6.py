class Auto:
    pocet_aut = 0  # premenna triedy

    def __init__(self, znacka):
        self.znacka = znacka
        Auto.pocet_aut += 1

    @classmethod # metoda triedy
    def kolko_aut(cls):
        print(f"Pocet aut: {cls.pocet_aut}")

Auto("Blesk")
Auto("Salli")
Auto.kolko_aut()
