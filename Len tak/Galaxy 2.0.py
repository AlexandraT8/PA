import turtle
import colorsys
import math
import random

random.seed(7)
TILT = 0.45

screen = turtle.Screen()
screen.setup(width=780, height=480)
screen.bgcolor("#03030b")
screen.colormode(1.0)

# Čím menšie číslo, tým pomalšie kreslenie (napr. 10 = pomalšie, 25 = akurát, 60 = rýchlejšie)
screen.tracer(25)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.penup()

COS_TILT = math.cos(TILT)
SIN_TILT = math.sin(TILT)

def glow(h, v=1.0):
    return colorsys.hsv_to_rgb(h % 1, 0.7, v)

def place(x, y):
    y *= 0.55
    t.goto(x * COS_TILT - y * SIN_TILT, x * SIN_TILT + y * COS_TILT)

def stars():
    for _ in range(140):
        x = random.randint(-385, 385)
        y = random.randint(-235, 235)
        t.goto(x, y)
        t.dot(random.randint(1, 3), "white")

def dust():
    for _ in range(700):
        r = random.gauss(0, 120)
        a = random.gauss(0, 6.283)
        place(r * math.cos(a), r * math.sin(a))
        t.dot(random.randint(2, 4), glow(0.7, 0.3))

def arms(count):
    for i in range(count):
        d = i / count
        r = 10 + d * 290
        s = 4 + d * 26
        hue = 0.13 - d * 0.55
        for k in range(4):
            a = k * math.pi / 2 + d * 5.5
            x = r * math.cos(a) + random.gauss(0, s)
            y = r * math.sin(a) + random.gauss(0, s)
            place(x, y)
            v = random.uniform(0.6, 1)
            size = random.randint(2, 4)
            t.dot(size, glow(hue, v))

def core():
    for _ in range(260):
        r = random.gauss(0, 26)
        a = random.uniform(0, 6.283)
        place(r * math.cos(a), r * math.sin(a))
        t.dot(random.randint(2, 5), glow(0.12))

def sparkle():
    for _ in range(40):
        r = random.gauss(0, 150)
        a = random.uniform(0, 6.283)
        place(r * math.cos(a), r * math.sin(a))
        t.dot(random.randint(5, 8), "white")

stars()
dust()
arms(900)
core()
sparkle()
t.goto(0, 0)
t.dot(26, "#fff3c4")

# Dôležité: zobrazí posledné bodky, ktoré ostali v zásobníku po delení 25
screen.update()
turtle.done()