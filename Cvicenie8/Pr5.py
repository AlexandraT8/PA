class Clovek:
    def __init__(self, meno):  # konstruktor
        self.meno = meno
        print(f"{self.meno} je tu")

    def __del__(self):  # destruktor
        print(f"{self.meno} bol fuč")


osoba = Clovek("Mario")
del osoba