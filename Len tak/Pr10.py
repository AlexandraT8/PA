class Pes:
    def __init__(self, meno, rasa):
        self.meno = meno
        self.rasa = rasa

    def stekaj(self):
        print(f"{self.meno} rasy {self.rasa} robi: HAF HAF")



pes1 = Pes("HAVO", "Klokan")
pes1.stekaj()