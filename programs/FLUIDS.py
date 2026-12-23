import math

W = 26  # screen width

def pause():
    input("[enter] ")

def num(t):
    while True:
        s = input(t)
        if not s.strip():
            return None
        try:
            return float(s)
        except (ValueError, TypeError):
            print("not a number")

# print s, cut to fit the screen
def line(s):
    while len(s) > W:
        print(s[:W])
        s = s[W:]
    print(s)

# number -> short text, 4 decimals or 3.7e-7
def nice(x):
    if x == 0:
        return "0"
    if x < 0:
        return "-" + nice(-x)
    if x < 0.01 or x >= 1000000:
        e = int(math.floor(math.log(x) / math.log(10) + 1e-9))
        return nice(x / 10.0 ** e) + "e" + str(e)
    n = int(x * 10000 + 0.5)
    s = str(n // 10000)
    d = str(10000 + n % 10000)[1:]
    while d and d[-1] == "0":
        d = d[:-1]
    return s + "." + d if d else s

# put the known values q into eq
def plug(eq, q):
    i = eq.find("=") + 1
    out = eq[:i]
    w = ""
    for c in eq[i:] + " ":
        if c.isalpha() or c.isdigit():
            w += c
        else:
            if q.get(w) is not None:
                w = nice(q[w])
                if w[0] == "-":
                    w = "(" + w + ")"
            out += w + c
            w = ""
    return out[:-1]

def show(l, v, u):
    line((l + " = " + nice(v) + " " + u).strip())

# 1) equation 2) numbers in 3) answer
def solve(eq, q, v, u):
    line("1) " + eq)
    line("2) " + plug(eq, q))
    show("3) " + eq[:eq.find("=")], v, u)

G = 9.8

# ---------- MENU ----------
def menu():
    while True:
        print("\nPHYSIX: FLUIDS")
        print("1 Pressure")
        print("2 Buoyancy")
        print("3 Continuity")
        print("4 Bernoulli")
        print("5 Waves")
        print("0 Quit")

        c = input(">")

        try:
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
        except ZeroDivisionError:
            print("undefined (div by 0)")
            pause()

# ---------- PRESSURE ----------
def pressure():
    print("\nPRESSURE")
    print("1 P = F / A")
    print("2 P = P0 + rho g h")

    c = input(">")

    if c == "1":
        F = num("F force N:")
        A = num("A area m^2:")
        if None in [F, A]:
            print("missing value(s)")
        else:
            solve("P=F/A", {"F": F, "A": A}, F / A, "Pa")
    elif c == "2":
        print("P0: pressure at surface")
        print("(open air = 101325 Pa)")
        P0 = num("P0 Pa:")
        rho = num("rho density kg/m^3:")
        h = num("h depth m:")
        if None in [P0, rho, h]:
            print("missing value(s)")
        else:
            P = P0 + rho * G * h
            solve("P=P0+rho*g*h", {"P0": P0, "rho": rho, "g": G, "h": h}, P, "Pa")
            show("P", P / 101325, "atm")
    else:
        return

    pause()

# ---------- BUOYANCY ----------
def buoyancy():
    print("\nBUOYANCY: Fb = rho V g")
    print("Fb = weight of the fluid")
    print("pushed aside")

    rho = num("rho fluid kg/m^3:")
    V = num("V under fluid m^3:")
    m = num("m kg (blank=skip):")
    if None in [rho, V]:
        print("missing value(s)")
        pause()
        return

    Fb = rho * V * G
    q = {"rho": rho, "V": V, "g": G, "m": m, "Fb": Fb}
    solve("Fb=rho*V*g", q, Fb, "N")

    if m is not None:
        F = m * G - Fb
        solve("Fnet=m*g-Fb", q, F, "N")
        if F > 0:
            print("+ is down: it sinks")
        elif F < 0:
            print("- is up: it rises")
        else:
            print("0: neutral, it stays")

    pause()

# ---------- CONTINUITY ----------
def continuity():
    print("\nCONTINUITY")
    print("A1 v1 = A2 v2")
    print("Narrow pipe = faster flow")
    print("Leave the unknown blank")

    A1 = num("A1 area m^2:")
    v1 = num("v1 m/s:")
    A2 = num("A2 area m^2:")
    v2 = num("v2 m/s:")
    q = {"A1": A1, "v1": v1, "A2": A2, "v2": v2}

    if [A1, v1, A2, v2].count(None) != 1:
        print("Need exactly 3 values")
        pause()
        return

    if v2 is None:
        solve("v2=A1*v1/A2", q, A1 * v1 / A2, "m/s")
    elif v1 is None:
        v1 = A2 * v2 / A1
        solve("v1=A2*v2/A1", q, v1, "m/s")
    elif A1 is None:
        A1 = A2 * v2 / v1
        solve("A1=A2*v2/v1", q, A1, "m^2")
    else:
        solve("A2=A1*v1/v2", q, A1 * v1 / v2, "m^2")

    print("Flow rate Q = A v")
    show("Q", A1 * v1, "m^3/s")
    pause()

# ---------- BERNOULLI ----------
def bernoulli():
    print("\nBERNOULLI")
    print("P + 1/2 rho v^2 + rho g h")
    print("is the same at 1 and 2.")
    print("Leave the unknown blank")

    rho = num("rho density kg/m^3:")
    P1 = num("P1 Pa:")
    v1 = num("v1 m/s:")
    h1 = num("h1 height m:")
    P2 = num("P2 Pa:")
    v2 = num("v2 m/s:")
    h2 = num("h2 height m:")
    q = {"rho": rho, "P1": P1, "v1": v1, "h1": h1,
         "P2": P2, "v2": v2, "h2": h2, "g": G}

    if rho is None or [P1, v1, h1, P2, v2, h2].count(None) != 1:
        print("Need rho and 1 blank")
        pause()
        return

    if P1 is None:
        solve("P1=P2+0.5*rho*(v2^2-v1^2)+rho*g*(h2-h1)", q,
              P2 + 0.5 * rho * (v2 * v2 - v1 * v1) + rho * G * (h2 - h1), "Pa")
    elif P2 is None:
        solve("P2=P1+0.5*rho*(v1^2-v2^2)+rho*g*(h1-h2)", q,
              P1 + 0.5 * rho * (v1 * v1 - v2 * v2) + rho * G * (h1 - h2), "Pa")
    elif v1 is None:
        root("v1=sqrt(v2^2+2*(P2-P1)/rho+2*g*(h2-h1))", q,
             v2 * v2 + 2 * (P2 - P1) / rho + 2 * G * (h2 - h1))
    elif v2 is None:
        root("v2=sqrt(v1^2+2*(P1-P2)/rho+2*g*(h1-h2))", q,
             v1 * v1 + 2 * (P1 - P2) / rho + 2 * G * (h1 - h2))
    elif h1 is None:
        solve("h1=h2+(P2-P1)/(rho*g)+(v2^2-v1^2)/(2*g)", q,
              h2 + (P2 - P1) / (rho * G) + (v2 * v2 - v1 * v1) / (2 * G), "m")
    else:
        solve("h2=h1+(P1-P2)/(rho*g)+(v1^2-v2^2)/(2*g)", q,
              h1 + (P1 - P2) / (rho * G) + (v1 * v1 - v2 * v2) / (2 * G), "m")

    pause()

def root(eq, q, val):
    if val < 0:
        print("no real solution")
    else:
        solve(eq, q, math.sqrt(val), "m/s")

# ---------- WAVES ----------
def waves():
    print("\nWAVES: v = f lam")
    print("lam: length of one wave")
    print("Leave the unknown blank")

    v = num("v speed m/s:")
    f = num("f frequency Hz:")
    lam = num("lam wavelength m:")
    q = {"v": v, "f": f, "lam": lam}

    if [v, f, lam].count(None) != 1:
        print("Need exactly 2 values")
        pause()
        return

    if v is None:
        solve("v=f*lam", q, f * lam, "m/s")
    elif f is None:
        f = v / lam
        solve("f=v/lam", q, f, "Hz")
    else:
        solve("lam=v/f", q, v / f, "m")

    q["f"] = f
    solve("T=1/f", q, 1 / f, "s")
    pause()

menu()
