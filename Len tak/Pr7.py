class Stvorec:
    def __init__(self, strana):
        self.strana = strana

    def obvod(self):
        return 4 * self.strana

s1 = Stvorec(6)
print(s1.obvod())
