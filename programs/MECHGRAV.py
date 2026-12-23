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

def missing(vals):
    if None in vals:
        print("missing value(s)")
        pause()
        return True
    return False

# ---------- MENU ----------
def menu():
    while True:
        print("\nPHYSIX: MECHGRAV")
        print("1 Momentum and Impulse")
        print("2 Collisions")
        print("3 Circular Motion")
        print("4 Gravitation")
        print("5 Torque")
        print("0 Quit")

        c = input(">")

        try:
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
        except ZeroDivisionError:
            print("undefined (div by 0)")
            pause()

# ---------- MOMENTUM ----------
def momentum():
    print("\nMOMENTUM AND IMPULSE")
    print("1 p = m v")
    print("2 J = F t")
    print("3 dp = m (v2 - v1)")

    c = input(">")

    if c == "1":
        m = num("m mass kg:")
        v = num("v velocity m/s:")
        if missing([m, v]):
            return
        solve("p=m*v", {"m": m, "v": v}, m * v, "kg m/s")
    elif c == "2":
        F = num("F avg force N:")
        t = num("t time s:")
        if missing([F, t]):
            return
        solve("J=F*t", {"F": F, "t": t}, F * t, "N s")
    elif c == "3":
        m = num("m mass kg:")
        v1 = num("v1 before m/s:")
        v2 = num("v2 after m/s:")
        if missing([m, v1, v2]):
            return
        solve("dp=m*(v2-v1)", {"m": m, "v1": v1, "v2": v2}, m * (v2 - v1), "N s")
        print("dp = impulse J")
    else:
        return

    pause()

# ---------- COLLISIONS ----------
def collisions():
    print("\nCOLLISIONS")
    print("1 Elastic (KE is kept)")
    print("2 Inelastic (they stick)")

    c = input(">")
    if c != "1" and c != "2":
        return

    print("Left is negative")
    m1 = num("m1 kg:")
    m2 = num("m2 kg:")
    v1 = num("v1 before m/s:")
    v2 = num("v2 before m/s:")
    if missing([m1, m2, v1, v2]):
        return

    q = {"m1": m1, "m2": m2, "v1": v1, "v2": v2}
    total = m1 + m2

    if c == "1":
        solve("v1f=((m1-m2)*v1+2*m2*v2)/(m1+m2)", q,
              ((m1 - m2) * v1 + 2 * m2 * v2) / total, "m/s")
        pause()
        solve("v2f=((m2-m1)*v2+2*m1*v1)/(m1+m2)", q,
              ((m2 - m1) * v2 + 2 * m1 * v1) / total, "m/s")
    else:
        solve("vf=(m1*v1+m2*v2)/(m1+m2)", q, (m1 * v1 + m2 * v2) / total, "m/s")

    pause()

# ---------- CIRCULAR ----------
def circular():
    print("\nCIRCULAR MOTION")
    print("1 a = v^2 / r (to center)")
    print("2 T = 2 pi r / v")
    print("3 v = 2 pi r / T")
    print("4 w = v / r")

    c = input(">")
    if c not in ("1", "2", "3", "4"):
        return

    r = num("r radius m:")
    if c == "3":
        T = num("T period s:")
        if missing([T, r]):
            return
        solve("v=2*pi*r/T", {"r": r, "T": T}, 2 * math.pi * r / T, "m/s")
        pause()
        return

    v = num("v speed m/s:")
    if missing([v, r]):
        return
    q = {"v": v, "r": r}
    if c == "1":
        solve("a=v^2/r", q, v * v / r, "m/s^2")
    elif c == "2":
        solve("T=2*pi*r/v", q, 2 * math.pi * r / v, "s")
    else:
        solve("w=v/r", q, v / r, "rad/s")

    pause()

# ---------- GRAVITATION ----------
def gravitation():
    G = 6.674e-11

    print("\nGRAVITATION")
    print("G = 6.674e-11")
    print("1 F = G m1 m2 / r^2")
    print("2 g = G M / R^2")
    print("3 T = 2pi sqrt(r^3/(GM))")

    c = input(">")

    if c == "1":
        m1 = num("m1 kg:")
        m2 = num("m2 kg:")
        r = num("r between centers m:")
        if missing([m1, m2, r]):
            return
        solve("F=G*m1*m2/r^2", {"G": G, "m1": m1, "m2": m2, "r": r},
              G * m1 * m2 / (r * r), "N")
    elif c == "2":
        M = num("M planet kg:")
        R = num("R from center m:")
        if missing([M, R]):
            return
        solve("g=G*M/R^2", {"G": G, "M": M, "R": R}, G * M / (R * R), "m/s^2")
    elif c == "3":
        M = num("M center mass kg:")
        r = num("r orbit radius m:")
        if missing([M, r]):
            return
        val = r ** 3 / (G * M)
        if val < 0:
            print("no real solution")
        else:
            solve("T=2*pi*sqrt(r^3/(G*M))", {"G": G, "M": M, "r": r},
                  2 * math.pi * math.sqrt(val), "s")
    else:
        return

    pause()

# ---------- TORQUE ----------
def torque():
    print("\nTORQUE (turning force)")
    print("tau = r F sin(th)")
    print("th: between r and F")

    r = num("r from pivot m:")
    F = num("F force N:")
    th = num("th angle deg:")
    if missing([r, F, th]):
        return

    s = round(math.sin(math.radians(th)), 10)
    solve("tau=r*F*sin(th)", {"r": r, "F": F, "th": th}, r * F * s, "N m")
    pause()

menu()
