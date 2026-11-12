class Student():
    pocet_studentov = 0 #premenna triedy

    def __init__(self, meno):
        self.meno = meno
        Student.pocet_studentov = Student.pocet_studentov +1

    def __del__(self):
        print("Left the chat")
        Student.pocet_studentov -=1
    def pozdrav(self): # metoda objektu
        print(f"Ahoj, ja som {self.meno}")

    @classmethod
    def kolko_je_studentov(cls): #metoda triedy
        print(f"Pocet studentov: {cls.pocet_studentov}")

    @staticmethod
    def info():  # pomocna / staticka metoda
        print("Toto je trieda student")

student1 = Student("Martin")
student2 = Student("Mario")

student1.pozdrav()
Student.kolko_je_studentov()
Student.info()