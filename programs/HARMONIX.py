import math

def p():
    input("Enter ")

def num(t):
    while True:
        s = input(t)
        if not s.strip():
            return None
        try:
            return float(s)
        except (ValueError, TypeError):
            print("bad")

def numint(t):
    while True:
        s = input(t)
        if not s.strip():
            return None
        try:
            return int(float(s))
        except (ValueError, TypeError):
            print("bad")

def show(l, v, u):
    if v is None:
        print(l, "=?")
    else:
        print(l, "=", round(v, 4), u)

# ---------- MENU ----------
def menu():
    while True:
        print("\nPHY OSC")
        print("1 Spring")
        print("2 Pendulum")
        print("3 SHM motion")
        print("4 Harmonics")
        print("0 Quit")

        c = input(">")

        if c == "1":
            spring()
        elif c == "2":
            pendulum()
        elif c == "3":
            shm()
        elif c == "4":
            harmonics()
        elif c == "0":
            break

# ---------- SPRING ----------
def spring():
    print("T = 2pi sqrt(m/k)")
    print("w = sqrt(k/m)")

    m = num("m:")
    k = num("k:")
    A = num("A (blank=skip vmax/amax):")
    if None in [m, k]:
        print("missing value(s)")
        p()
        return

    try:
        T = 2 * math.pi * math.sqrt(m / k)
        w = math.sqrt(k / m)
    except ZeroDivisionError:
        print("undefined (div by 0)")
        p()
        return

    show("T", T, "s")
    show("f", 1 / T, "Hz")
    show("w", w, "rad/s")

    if A is not None:
        show("vmax", w * A, "m/s")
        show("amax", w * w * A, "m/s^2")

    p()

# ---------- PENDULUM ----------
def pendulum():
    print("T = 2pi sqrt(L/g)")

    L = num("L (blank to solve L from T):")

    if L is not None:
        T = 2 * math.pi * math.sqrt(L / 9.8)
        show("T", T, "s")
        show("f", 1 / T, "Hz")
    else:
        T = num("T:")
        if T is None:
            return
        L = 9.8 * (T / (2 * math.pi)) ** 2
        show("L", L, "m")

    p()

# ---------- SHM ----------
def shm():
    print("x=A cos(wt+phi)")
    print("v=-Aw sin(...)")
    print("a=-Aw^2 cos(...)")

    A = num("A:")
    w = num("w:")
    t = num("t:")
    ph = num("phi deg:")

    if None in [A, w, t, ph]:
        print("missing value(s)")
        p()
        return

    ph = math.radians(ph)

    x = A * math.cos(w * t + ph)
    v = -A * w * math.sin(w * t + ph)
    a = -A * w * w * math.cos(w * t + ph)

    show("x", x, "m")
    show("v", v, "m/s")
    show("a", a, "m/s^2")
    p()

# ---------- HARMONICS ----------
def harmonics():
    print("1 open-open: f = n v / 2L")
    print("2 closed-open: f = n v / 4L")

    c = input(">")

    L = num("L:")
    v = num("v:")

    if None in [L, v]:
        print("missing value(s)")
        p()
        return

    n = numint("n:")
    if n is None or n < 1:
        print("missing value(s)")
        p()
        return

    try:
        if c == "1":
            for i in range(1, n + 1):
                print(i, round(i * v / (2 * L), 3))
        else:
            k = 1
            for _ in range(n):
                print(k, round(k * v / (4 * L), 3))
                k += 2
    except ZeroDivisionError:
        print("undefined (div by 0)")

    p()

menu()
