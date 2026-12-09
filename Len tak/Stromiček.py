import math
import random
import time
import tkinter as tk

SIRKA, VYSKA = 850, 720
POZADIE = "#080c1a"
UROVEN_ZEME = 205  # Presne pod kmeňom stromčeka

ZELENE_ODTIENE = [(15, 130, 50), (25, 165, 65), (35, 195, 80), (10, 100, 40)]
FARBY_SVETIELOK = [
    (255, 50, 50),    # Červená
    (255, 215, 0),    # Zlatá
    (0, 190, 255),    # Modrá
    (255, 60, 220),   # Ružová
    (255, 255, 255),  # Biela
]


def rgb_na_hex(r, g, b):
    r = max(0, min(255, int(r)))
    g = max(0, min(255, int(g)))
    b = max(0, min(255, int(b)))
    return f"#{r:02x}{g:02x}{b:02x}"


class Bod3D:
    def __init__(self, x, y, z, farba, velkost, typ="ihlicie"):
        self.x = x
        self.y = y
        self.z = z
        self.farba = farba
        self.velkost = velkost
        self.typ = typ
        self.faza = random.uniform(0, math.pi * 2)


def generuj_stromcek():
    body = []
    vyska_stromu = 330
    max_polomer = 145

    # 1. Kmeň (končí na úrovni zeme y = 205)
    for y in range(145, UROVEN_ZEME, 8):
        for uhol_deg in range(0, 360, 30):
            uhol = math.radians(uhol_deg)
            r = 20
            body.append(Bod3D(r * math.cos(uhol), y, r * math.sin(uhol), (101, 67, 33), 4, "kmen"))

    # 2. Koruna stromčeka (ihličie)
    for _ in range(750):
        pomer = random.random() ** 0.85
        y = -185 + pomer * vyska_stromu
        vlna = 1 + 0.12 * math.sin(pomer * math.pi * 12)
        max_r = pomer * max_polomer * vlna
        r = max_r * math.sqrt(random.random())
        uhol = random.uniform(0, math.pi * 2)

        x = r * math.cos(uhol)
        z = r * math.sin(uhol)
        farba = random.choice(ZELENE_ODTIENE)
        body.append(Bod3D(x, y, z, farba, random.randint(3, 5), "ihlicie"))

    # 3. Špirálová svetelná reťaz
    pocet_svetielok = 120
    for i in range(pocet_svetielok):
        pomer = i / pocet_svetielok
        y = -175 + pomer * (vyska_stromu - 15)
        r = pomer * max_polomer + 4
        uhol = pomer * math.pi * 14

        x = r * math.cos(uhol)
        z = r * math.sin(uhol)
        farba = FARBY_SVETIELOK[i % len(FARBY_SVETIELOK)]
        body.append(Bod3D(x, y, z, farba, 5, "svetielko"))

    # 4. 3D Hviezda na vrchole
    for _ in range(35):
        uhol1 = random.uniform(0, math.pi * 2)
        uhol2 = random.uniform(0, math.pi)
        r = random.uniform(0, 16)
        x = r * math.sin(uhol2) * math.cos(uhol1)
        y = -200 + r * math.cos(uhol2)
        z = r * math.sin(uhol2) * math.sin(uhol1)
        body.append(Bod3D(x, y, z, (255, 235, 80), 4, "hviezda"))

    return body


class VianocnyStromcekApp:
    def __init__(self, root):
        self.root = root
        self.root.title("3D Vianočný stromček 🎄")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=SIRKA, height=VYSKA, bg=POZADIE, highlightthickness=0)
        self.canvas.pack()

        self.body_stromu = generuj_stromcek()

        # Padajúce vločky
        self.sneh = [
            [random.uniform(-380, 380), random.uniform(-340, UROVEN_ZEME), random.uniform(-380, 380)]
            for _ in range(180)
        ]

        # Napadaný sneh na zemi: zoznam (x, y, z, velkost)
        self.napadany_sneh = []
        self.max_napadaneho_snehu = 900
        self.celkova_vyska_vrstvy = 0.0

        self.uhol_rotacie = 0.0
        self.automaticka_rotacia = True
        self.posledny_cas = time.time()
        self.celkovy_cas = 0.0
        self.posledne_x_mysi = None
        self.sneh_pada = True

        # Ovládanie myšou a klávesnicou
        self.canvas.bind("<ButtonPress-1>", self.stlacenie_mysi)
        self.canvas.bind("<B1-Motion>", self.tahanie_mysou)
        self.root.bind("<space>", self.prepni_rotaciu)
        self.root.bind("<Left>", lambda e: self.otoc(-0.12))
        self.root.bind("<Right>", lambda e: self.otoc(0.12))
        self.root.bind("<r>", self.odhrn_sneh)
        self.root.bind("<R>", self.odhrn_sneh)
        self.root.bind("<s>", self.prepni_sneh)
        self.root.bind("<S>", self.prepni_sneh)

        self.animuj()

    def stlacenie_mysi(self, event):
        self.posledne_x_mysi = event.x

    def tahanie_mysou(self, event):
        if self.posledne_x_mysi is not None:
            dx = event.x - self.posledne_x_mysi
            self.uhol_rotacie += dx * 0.01
            self.posledne_x_mysi = event.x

    def prepni_rotaciu(self, event):
        self.automaticka_rotacia = not self.automaticka_rotacia

    def otoc(self, delta):
        self.uhol_rotacie += delta

    def odhrn_sneh(self, event):
        self.napadany_sneh.clear()
        self.celkova_vyska_vrstvy = 0.0

    def prepni_sneh(self, event):
        self.sneh_pada = not self.sneh_pada

    def animuj(self):
        teraz = time.time()
        dt = min(0.05, teraz - self.posledny_cas)
        self.posledny_cas = teraz
        self.celkovy_cas += dt

        if self.automaticka_rotacia:
            self.uhol_rotacie += 0.65 * dt

        self.canvas.delete("all")

        # Nočná obloha: mesiac a jemne blikajúce hviezdy
        self.canvas.create_oval(685, 65, 745, 125, fill="#ffe9a6", outline="")
        self.canvas.create_oval(705, 50, 755, 105, fill=POZADIE, outline="")
        for i in range(32):
            sx = (i * 137 + 41) % SIRKA
            sy = (i * 73 + 22) % 245
            jas = int(145 + 100 * (0.5 + 0.5 * math.sin(self.celkovy_cas * 2 + i)))
            farba_hviezdy = rgb_na_hex(jas, jas, min(255, jas + 15))
            self.canvas.create_oval(sx, sy, sx + 2, sy + 2, fill=farba_hviezdy, outline="")

        # Darčeky pod stromčekom
        for x, y, farba in [(310, 584, "#d93636"), (390, 600, "#2878d0"), (485, 580, "#e5b72f")]:
            self.canvas.create_rectangle(x, y, x + 58, y + 42, fill=farba, outline="#f7e7b0", width=2)
            self.canvas.create_rectangle(x + 24, y, x + 34, y + 42, fill="#fff0c2", outline="")
            self.canvas.create_rectangle(x, y + 15, x + 58, y + 23, fill="#fff0c2", outline="")
            self.canvas.create_oval(x + 19, y - 9, x + 31, y + 3, outline="#fff0c2", width=3)
            self.canvas.create_oval(x + 28, y - 9, x + 40, y + 3, outline="#fff0c2", width=3)

        vsetky_prvky = []

        # 1. Aktualizácia padajúceho snehu a ukladanie na zem
        for vlocka in self.sneh:
            if self.sneh_pada:
                vlocka[1] += 65 * dt
                vlocka[0] += math.sin(self.celkovy_cas + vlocka[2]) * 12 * dt

            aktualna_zem = UROVEN_ZEME - self.celkova_vyska_vrstvy
            if self.sneh_pada and vlocka[1] >= aktualna_zem:
                # Uložíme vločku na zem (v okruhu do 340 jednotiek od stredu)
                vzdialenost_od_stredu = math.hypot(vlocka[0], vlocka[2])
                if vzdialenost_od_stredu < 340:
                    # Mierne kopčeky (v strede a v závejoch trochu vyššie)
                    nerovnost = random.uniform(0, 4.5)
                    y_dopadu = aktualna_zem - nerovnost
                    velkost_kopy = random.uniform(4.5, 8.0)

                    if len(self.napadany_sneh) < self.max_napadaneho_snehu:
                        self.napadany_sneh.append((vlocka[0], y_dopadu, vlocka[2], velkost_kopy))
                    else:
                        # Keď je snehu veľa, prepisujeme najstaršie spodné vrstvy a jemne zvyšujeme pokrývku
                        self.napadany_sneh.pop(0)
                        self.napadany_sneh.append((vlocka[0], y_dopadu, vlocka[2], velkost_kopy))

                    if self.celkova_vyska_vrstvy < 18:
                        self.celkova_vyska_vrstvy += 0.015

                # Reset vločky späť na oblohu
                vlocka[0] = random.uniform(-380, 380)
                vlocka[1] = random.uniform(-360, -320)
                vlocka[2] = random.uniform(-380, 380)

            vsetky_prvky.append((vlocka[0], vlocka[1], vlocka[2], (210, 225, 255), 2, "sneh", 0))

        # 2. Pridanie napadaného snehu na zemi do 3D scény
        for nx, ny, nz, nvel in self.napadany_sneh:
            vsetky_prvky.append((nx, ny, nz, (235, 245, 255), nvel, "zem_sneh", 0))

        # 3. Pridanie bodov stromčeka
        for b in self.body_stromu:
            vsetky_prvky.append((b.x, b.y, b.z, b.farba, b.velkost, b.typ, b.faza))

        # 3D rotácia a perspektívna projekcia
        cos_a = math.cos(self.uhol_rotacie)
        sin_a = math.sin(self.uhol_rotacie)
        fov = 620
        vzdialenost = 600

        vykreslovaci_zoznam = []
        for x, y, z, farba, velkost, typ, faza in vsetky_prvky:
            rx = x * cos_a - z * sin_a
            rz = x * sin_a + z * cos_a
            z_kamera = rz + vzdialenost

            if z_kamera > 10:
                faktor = fov / z_kamera
                px = SIRKA / 2 + rx * faktor
                py = VYSKA / 2 + y * faktor + 20
                p_vel = max(1, velkost * faktor)
                vykreslovaci_zoznam.append((z_kamera, px, py, p_vel, farba, typ, faza))

        # Zoradenie podľa hĺbky (Z-sorting)
        vykreslovaci_zoznam.sort(key=lambda item: item[0], reverse=True)

        # Vykreslenie na plátno
        for z_kam, px, py, p_vel, farba, typ, faza in vykreslovaci_zoznam:
            if -20 <= px < SIRKA + 20 and -20 <= py < VYSKA + 20:
                if typ == "svetielko":
                    pulz = 0.65 + 0.35 * math.sin(self.celkovy_cas * 4.5 + faza)
                    farba_hex = rgb_na_hex(farba[0] * pulz, farba[1] * pulz, farba[2] * pulz)
                    ziara_hex = rgb_na_hex(farba[0] * 0.25 * pulz, farba[1] * 0.25 * pulz, farba[2] * 0.25 * pulz)
                    r_z = p_vel + 3
                    self.canvas.create_oval(px - r_z, py - r_z, px + r_z, py + r_z, fill=ziara_hex, outline="")
                    self.canvas.create_oval(px - p_vel, py - p_vel, px + p_vel, py + p_vel, fill=farba_hex, outline="")
                elif typ == "hviezda":
                    pulz = 0.8 + 0.2 * math.sin(self.celkovy_cas * 6 + faza)
                    farba_hex = rgb_na_hex(farba[0] * pulz, farba[1] * pulz, farba[2] * pulz)
                    r_z = p_vel + 4
                    self.canvas.create_oval(px - r_z, py - r_z, px + r_z, py + r_z, fill="#504614", outline="")
                    self.canvas.create_oval(px - p_vel, py - p_vel, px + p_vel, py + p_vel, fill=farba_hex, outline="")
                else:
                    tien = max(0.35, min(1.05, 600 / z_kam))
                    farba_hex = rgb_na_hex(farba[0] * tien, farba[1] * tien, farba[2] * tien)
                    self.canvas.create_oval(px - p_vel, py - p_vel, px + p_vel, py + p_vel, fill=farba_hex, outline="")

        # Texty
        self.canvas.create_text(
            SIRKA // 2, 35,
            text="★ ŠŤASTNÉ A VESELÉ VIANOCE ★",
            fill="#ffd750", font=("Arial", 20, "bold")
        )
        self.canvas.create_text(
            SIRKA // 2, VYSKA - 25,
            text=f"Myš / šípky: otáčanie | MEDZERNÍK: rotácia {'zapnutá' if self.automaticka_rotacia else 'vypnutá'} | S: sneh {'zapnutý' if self.sneh_pada else 'zastavený'} | R: odpratať sneh",
            fill="#96aac8", font=("Arial", 10)
        )

        self.root.after(20, self.animuj)


if __name__ == "__main__":
    hlavne_okno = tk.Tk()
    app = VianocnyStromcekApp(hlavne_okno)
    hlavne_okno.mainloop()
