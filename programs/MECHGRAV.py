import math

def pause():
    input("--- Enter ---")

def num(t):
    while True:
        s = input(t)
        if not s.strip():
            return None
        try:
            return float(s)
        except (ValueError, TypeError):
            print("bad")

def show(l, v, u):
    if v is not None:
        print(l, "=", round(v, 4), u)
    else:
        print(l, "= ?")

# ---------- MENU ----------
def menu():
    while True:
        print("")
        print("MECHANICS CORE")
        print("1) Momentum and Impulse")
        print("2) Collisions")
        print("3) Circular Motion")
        print("4) Gravitation")
        print("5) Torque")
        print("0) Quit")
        print("")

        c = input(">")

        if c == "1":
            momentum()
        elif c == "2":
            collisions()
        elif c == "3":
            circular()
        elif c == "4":
            gravitation()
        elif c == "5":
            torque()
        elif c == "0":
            break

# ---------- MOMENTUM ----------
def momentum():
    print("")
    print("Momentum and Impulse")
    print("p = m v")
    print("J = F t")
    print("dp = m (v2 - v1)")
    print("")

    c = input("1 p  2 J  3 dp: ")

    if c == "1":
        m = num("m: ")
        v = num("v: ")
        show("p", m * v if None not in [m, v] else None, "kg m/s")

    elif c == "2":
        F = num("F: ")
        t = num("t: ")
        show("J", F * t if None not in [F, t] else None, "N s")

    elif c == "3":
        m = num("m: ")
        v1 = num("v1: ")
        v2 = num("v2: ")
        show("dp", m * (v2 - v1) if None not in [m, v1, v2] else None, "N s")

    pause()

# ---------- COLLISIONS ----------
def collisions():
    print("")
    print("Collisions")
    print("1 Elastic")
    print("2 Inelastic (stick)")
    print("")

    c = input(">")

    if c == "1":
        m1 = num("m1: ")
        m2 = num("m2: ")
        v1 = num("v1: ")
        v2 = num("v2: ")

        if None in [m1, m2, v1, v2]:
            pause()
            return

        try:
            total = m1 + m2
            v1f = ((m1 - m2) * v1 + 2 * m2 * v2) / total
            v2f = ((m2 - m1) * v2 + 2 * m1 * v1) / total
            show("v1f", v1f, "m/s")
            show("v2f", v2f, "m/s")
        except ZeroDivisionError:
            print("undefined (div by 0)")

    elif c == "2":
        m1 = num("m1: ")
        m2 = num("m2: ")
        v1 = num("v1: ")
        v2 = num("v2: ")

        if None in [m1, m2, v1, v2]:
            pause()
            return

        try:
            vf = (m1 * v1 + m2 * v2) / (m1 + m2)
            show("vf", vf, "m/s")
        except ZeroDivisionError:
            print("undefined (div by 0)")

    pause()

# ---------- CIRCULAR ----------
def circular():
    print("")
    print("Circular Motion")
    print("a = v^2 / r")
    print("T = 2 pi r / v")
    print("v = 2 pi r / T")
    print("w = v / r")
    print("")

    c = input("1 a  2 T  3 v  4 w: ")

    try:
        if c == "1":
            v = num("v: ")
            r = num("r: ")
            if None in [v, r]:
                pause()
                return
            show("a_c", v * v / r, "m/s^2")

        elif c == "2":
            v = num("v: ")
            r = num("r: ")
            if None in [v, r]:
                pause()
                return
            show("T", 2 * math.pi * r / v, "s")

        elif c == "3":
            T = num("T: ")
            r = num("r: ")
            if None in [T, r]:
                pause()
                return
            show("v", 2 * math.pi * r / T, "m/s")

        elif c == "4":
            v = num("v: ")
            r = num("r: ")
            show("w", v / r if None not in [v, r] else None, "rad/s")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

# ---------- GRAVITATION ----------
def gravitation():
    G = 6.674e-11

    print("")
    print("Gravitation")
    print("Fg = G m1 m2 / r^2")
    print("g = G M / R^2")
    print("T = 2 pi sqrt(r^3 / GM)")
    print("")

    c = input("1 Fg  2 g  3 orbit: ")

    try:
        if c == "1":
            m1 = num("m1: ")
            m2 = num("m2: ")
            r = num("r: ")
            show("F", G * m1 * m2 / (r * r) if None not in [m1, m2, r] else None, "N")

        elif c == "2":
            M = num("M: ")
            R = num("R: ")
            show("g", G * M / (R * R) if None not in [M, R] else None, "m/s^2")

        elif c == "3":
            M = num("M: ")
            r = num("r: ")
            if None not in [M, r]:
                val = r ** 3 / (G * M)
                if val < 0:
                    print("no real solution")
                else:
                    show("T", 2 * math.pi * math.sqrt(val), "s")
            else:
                show("T", None, "s")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

# ---------- TORQUE ----------
def torque():
    print("")
    print("Torque")
    print("tau = r F sin(angle)")
    print("")

    r = num("r: ")
    F = num("F: ")
    angle = num("angle (deg): ")

    if None in [r, F, angle]:
        pause()
        return

    tau = r * F * math.sin(math.radians(angle))
    show("tau", tau, "N m")

    pause()

menu()
