import math
import random
import tkinter as tk

class ProVianocnaVlocka:
    def __init__(self, root):
        self.root = root
        self.root.title("Binárna vianočná vločka")
        self.root.resizable(False, False)

        self.W = 760
        self.H = 760
        self.cx = self.W / 2
        self.cy = self.H / 2

        self.canvas = tk.Canvas(
            root, width=self.W, height=self.H, bg="#050814", highlightthickness=0
        )
        self.canvas.pack()

        self.rotacia = 0.0
        self.cas = 0.0
        self.mys_x = 0.0
        self.mys_y = 0.0

        # Ovládanie vetra a náklonu myšou
        self.canvas.bind("<Motion>", self.pohyb_mysou)
        self.canvas.bind("<Leave>", self.odchod_mysou)

        # 1. Generovanie fraktálnej štruktúry vločky
        self.body = []
        self.vygeneruj_vlocku()

        # 2. Viacvrstvový padajúci binárny sneh (110 vločiek)
        self.sneh = []
        farby_snehu = ["#1d3557", "#2b5876", "#457b9d", "#a8dadc"]
        for _ in range(110):
            vrstva = random.random()  # 0 = ďaleko, 1 = blízko
            self.sneh.append({
                "x": random.uniform(0, self.W),
                "y": random.uniform(0, self.H),
                "vrstva": vrstva,
                "rychlost": 0.6 + vrstva * 2.6,
                "velkost": int(8 + vrstva * 6),
                "farba": farby_snehu[min(3, int(vrstva * 4))],
                "kyvanie": random.uniform(0, math.pi * 2),
                "znak": random.choice(["1", "0"])
            })

        self.animuj()

    def pohyb_mysou(self, event):
        self.mys_x = (event.x / self.W - 0.5) * 2
        self.mys_y = (event.y / self.H - 0.5) * 2

    def odchod_mysou(self, _):
        self.mys_x = 0.0
        self.mys_y = 0.0

    def pridaj_bod(self, x, y, velkost, farba):
        self.body.append({
            "x": x,
            "y": y,
            "velkost": velkost,
            "farba": farba,
            "vzdialenost": math.hypot(x, y),
            "znak": random.choice(["1", "0"])
        })

    def vygeneruj_vlocku(self):
        # Vnútorný šesťuholníkový prstenec
        for i in range(6):
            u1 = i * (math.pi / 3)
            u2 = (i + 1) * (math.pi / 3)
            r_kruh = 44
            x1, y1 = r_kruh * math.cos(u1), r_kruh * math.sin(u1)
            x2, y2 = r_kruh * math.cos(u2), r_kruh * math.sin(u2)
            for k in range(4):
                t = k / 4
                self.pridaj_bod(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, 10, "#ffffff")

        # 6 hlavných ramien s bočnými a sekundárnymi vetvičkami
        for rameno in range(6):
            zaklad_uhol = rameno * (math.pi / 3)
            for r in range(18, 285, 18):
                x = r * math.cos(zaklad_uhol)
                y = r * math.sin(zaklad_uhol)
                je_spicka = r > 245
                self.pridaj_bod(x, y, 14 if je_spicka else 12, "#ffffff" if je_spicka else "#64ffda")

                if r in [72, 126, 180, 234]:
                    dlzka = 96 if r == 126 else (78 if r == 180 else 44)
                    for strana in [-1, 1]:
                        u_vetvy = zaklad_uhol + strana * (math.pi / 3)
                        for vr in range(18, dlzka + 1, 18):
                            vx = x + vr * math.cos(u_vetvy)
                            vy = y + vr * math.sin(u_vetvy)
                            self.pridaj_bod(vx, vy, 10, "#90e0ef")

                            if r in [126, 180] and vr == 54:
                                for sub_strana in [-1, 1]:
                                    sub_uhol = u_vetvy + sub_strana * (math.pi / 3)
                                    for svr in range(16, 33, 16):
                                        self.pridaj_bod(
                                            vx + svr * math.cos(sub_uhol),
                                            vy + svr * math.sin(sub_uhol),
                                            8, "#caf0f8"
                                        )

    def animuj(self):
        self.canvas.delete("all")
        self.cas += 0.05

        # Jemná žiara za stredom vločky
        pulz = 170 + math.sin(self.cas * 1.5) * 20
        self.canvas.create_oval(
            self.cx - pulz, self.cy - pulz, self.cx + pulz, self.cy + pulz,
            fill="#0a162e", outline=""
        )

        # 1. Padajúci sneh
        for s in self.sneh:
            s["kyvanie"] += 0.03
            s["y"] += s["rychlost"]
            s["x"] += math.sin(s["kyvanie"]) * 0.6 + self.mys_x * (0.5 + s["vrstva"] * 2.5)

            if s["y"] > self.H + 10:
                s["y"] = -10
                s["x"] = random.uniform(0, self.W)
            if s["x"] > self.W + 10:
                s["x"] = -10
            elif s["x"] < -10:
                s["x"] = self.W + 10

            if random.random() < 0.02:
                s["znak"] = "1" if s["znak"] == "0" else "0"

            self.canvas.create_text(
                s["x"], s["y"], text=s["znak"], fill=s["farba"],
                font=("Consolas", s["velkost"])
            )

        # 2. Hlavná neónová vločka
        mierka = 1.0 + math.sin(self.cas) * 0.25
        cos_r = math.cos(self.rotacia) * mierka
        sin_r = math.sin(self.rotacia) * mierka
        posun_x = self.cx + self.mys_x * 32
        posun_y = self.cy + self.mys_y * 32

        for b in self.body:
            if random.random() < 0.03:
                b["znak"] = "1" if b["znak"] == "0" else "0"

            nx = posun_x + (b["x"] * cos_r - b["y"] * sin_r)
            ny = posun_y + (b["x"] * sin_r + b["y"] * cos_r)

            vlna = math.sin(self.cas * 2.2 - b["vzdialenost"] * 0.03)
            farba = "#ffffff" if vlna > 0.72 else b["farba"]

            # Jemný neónový tieň pod hlavným znakom
            if vlna > 0.4:
                self.canvas.create_text(
                    nx + 1, ny + 1, text=b["znak"], fill="#0077b6",
                    font=("Consolas", b["velkost"] + 2, "bold")
                )

            self.canvas.create_text(
                nx, ny, text=b["znak"], fill=farba,
                font=("Consolas", b["velkost"], "bold")
            )

        # Jadro vločky
        self.canvas.create_text(
            posun_x, posun_y, text="01", fill="#ffffff", font=("Consolas", 16, "bold")
        )

        self.rotacia += 0.012 + self.mys_x * 0.02
        self.root.after(25, self.animuj)

if __name__ == "__main__":
    okno = tk.Tk()
    app = ProVianocnaVlocka(okno)
    okno.mainloop()