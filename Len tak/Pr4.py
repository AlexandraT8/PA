class Mobil:
    def __init__(self, znacka, bateria):
        self.znacka = znacka
        self.bateria = bateria

    def nabi(self,percenta):
        self.bateria += percenta
        if self.bateria > 100:
            self.bateria = 100

    def stav(self):
        print(f"Mobil {self.znacka} ma: {self.bateria} % baterie")


mobil1 = Mobil("M", 35)
mobil1.nabi(30)
mobil1.stav()
