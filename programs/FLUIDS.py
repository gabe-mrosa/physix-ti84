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

def show(l, v, u):
    if v is None:
        print(l, "=?")
    else:
        print(l, "=", round(v, 4), u)

# ---------- MENU ----------
def menu():
    while True:
        print("\nPHY FLUID")
        print("1 Pressure")
        print("2 Buoyancy")
        print("3 Continuity")
        print("4 Bernoulli")
        print("5 Waves")
        print("0 Quit")

        c = input(">")

        if c == "1":
            pressure()
        elif c == "2":
            buoyancy()
        elif c == "3":
            continuity()
        elif c == "4":
            bernoulli()
        elif c == "5":
            waves()
        elif c == "0":
            break

# ---------- PRESSURE ----------
def pressure():
    print("P=F/A or P=P0+rho g h")

    c = input("1 F/A  2 P0+rho g h: ")

    if c == "1":
        F = num("F:")
        A = num("A:")
        if None in [F, A]:
            print("missing value(s)")
            p()
            return
        try:
            show("P", F / A, "Pa")
        except ZeroDivisionError:
            print("undefined (div by 0)")

    elif c == "2":
        P0 = num("P0:")
        rho = num("rho:")
        h = num("h:")
        if None in [P0, rho, h]:
            print("missing value(s)")
            p()
            return
        P = P0 + rho * 9.8 * h
        show("P", P, "Pa")
        show("atm", P / 101325, "atm")

    p()

# ---------- BUOYANCY ----------
def buoyancy():
    print("Fb = rho V g")

    rho = num("rho:")
    V = num("V:")
    if None in [rho, V]:
        print("missing value(s)")
        p()
        return

    Fb = rho * V * 9.8
    show("Fb", Fb, "N")

    m = num("m:")
    if m is not None:
        W = m * 9.8
        F = W - Fb
        if F > 0:
            show("down", F, "N")
        elif F < 0:
            show("up", -F, "N")
        else:
            print("neutral")

    p()

# ---------- CONTINUITY ----------
def continuity():
    print("A1 v1 = A2 v2")

    A1 = num("A1:")
    v1 = num("v1:")
    A2 = num("A2:")
    v2 = num("v2:")

    if [A1, v1, A2, v2].count(None) != 1:
        print("leave 1 blank")
        p()
        return

    try:
        if v2 is None:
            v2 = A1 * v1 / A2
            show("v2", v2, "m/s")
        elif v1 is None:
            v1 = A2 * v2 / A1
            show("v1", v1, "m/s")
        elif A1 is None:
            A1 = A2 * v2 / v1
            show("A1", A1, "m^2")
        elif A2 is None:
            A2 = A1 * v1 / v2
            show("A2", A2, "m^2")

        show("Q", A1 * v1, "m^3/s")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    p()

# ---------- BERNOULLI ----------
def bernoulli():
    print("P + 1/2 rho v^2 + rho g h = const")

    rho = num("rho:")

    P1 = num("P1:")
    v1 = num("v1:")
    h1 = num("h1:")
    P2 = num("P2:")
    v2 = num("v2:")
    h2 = num("h2:")

    if rho is None or [P1, v1, h1, P2, v2, h2].count(None) != 1:
        print("need rho and leave 1 blank")
        p()
        return

    g = 9.8

    def E(P, v, h):
        return P + 0.5 * rho * v * v + rho * g * h

    try:
        if P1 is None:
            show("P1", E(P2, v2, h2) - 0.5 * rho * v1 * v1 - rho * g * h1, "Pa")
        elif P2 is None:
            show("P2", E(P1, v1, h1) - 0.5 * rho * v2 * v2 - rho * g * h2, "Pa")
        elif v1 is None:
            val = (E(P2, v2, h2) - P1 - rho * g * h1) * 2 / rho
            if val < 0:
                print("no real solution")
            else:
                show("v1", math.sqrt(val), "m/s")
        elif v2 is None:
            val = (E(P1, v1, h1) - P2 - rho * g * h2) * 2 / rho
            if val < 0:
                print("no real solution")
            else:
                show("v2", math.sqrt(val), "m/s")
        elif h1 is None:
            show("h1", (E(P2, v2, h2) - P1 - 0.5 * rho * v1 * v1) / (rho * g), "m")
        elif h2 is None:
            show("h2", (E(P1, v1, h1) - P2 - 0.5 * rho * v2 * v2) / (rho * g), "m")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    p()

# ---------- WAVES ----------
def waves():
    print("v = f lambda")

    v = num("v:")
    f = num("f:")
    lam = num("lam:")

    if [v, f, lam].count(None) != 1:
        print("leave 1 blank")
        p()
        return

    try:
        if v is None:
            v = f * lam
            show("v", v, "m/s")
        elif f is None:
            f = v / lam
            show("f", f, "Hz")
        elif lam is None:
            lam = v / f
            show("lam", lam, "m")

        show("T", 1 / f, "s")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    p()

menu()
