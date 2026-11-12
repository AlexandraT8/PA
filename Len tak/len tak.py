import turtle

# Nastavenie pera a farby
pero = turtle.Turtle()
pero.color("red")
pero.fillcolor("red")
pero.pensize(3)
pero.speed(3) # Rýchlosť kreslenia (1 je najpomalšia, 10 najrýchlejšia)

# Začiatok kreslenia a vypĺňania farbou
pero.begin_fill()

# Kreslenie ľavej strany
pero.left(140)
pero.forward(180)

# Kreslenie ľavého oblúka
pero.circle(-90, 200)

# Nasmerovanie na pravý oblúk
pero.setheading(60)

# Kreslenie pravého oblúka
pero.circle(-90, 200)

# Kreslenie pravej strany
pero.forward(180)

# Ukončenie vypĺňania farbou
pero.end_fill()

# Skrytie pera (korytnačky), aby bolo vidieť len srdce
pero.hideturtle()

# Príkaz, aby okno po dokreslení zostalo otvorené
turtle.done()