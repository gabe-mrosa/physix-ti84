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

# ---------- MENU ----------
def menu():
    while True:
        print("\nPHYSIX: HARMONIX")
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
    print("MASS ON A SPRING")
    print("T: time for one cycle")

    m = num("m mass kg:")
    k = num("k spring N/m:")
    A = num("A amp m (blank=skip):")
    if None in [m, k]:
        print("missing value(s)")
        pause()
        return
    if m <= 0 or k <= 0:
        print("m and k must be > 0")
        pause()
        return

    w = math.sqrt(k / m)
    T = 2 * math.pi / w
    q = {"m": m, "k": k, "A": A, "T": T, "w": w}

    solve("T=2*pi*sqrt(m/k)", q, T, "s")
    solve("f=1/T", q, 1 / T, "Hz")
    solve("w=sqrt(k/m)", q, w, "rad/s")

    if A is not None:
        pause()
        print("Fastest at the middle")
        solve("vmax=w*A", q, w * A, "m/s")
        print("Most accel at the ends")
        solve("amax=w^2*A", q, w * w * A, "m/s^2")

    pause()

# ---------- PENDULUM ----------
def pendulum():
    print("T = 2pi sqrt(L/g)")
    print("Small swings only")

    L = num("L m (blank: use T):")
    T = num("T period s:") if L is None else None
    q = {"L": L, "T": T, "g": 9.8}

    if L is None and T is None:
        print("missing value(s)")
    elif (T if L is None else L) <= 0:
        print("must be > 0")
    elif L is not None:
        T = 2 * math.pi * math.sqrt(L / 9.8)
        solve("T=2*pi*sqrt(L/g)", q, T, "s")
        q["T"] = T
        solve("f=1/T", q, 1 / T, "Hz")
    else:
        solve("L=g*(T/(2*pi))^2", q, 9.8 * (T / (2 * math.pi)) ** 2, "m")

    pause()

# ---------- SHM ----------
def shm():
    print("x = A cos(w t + phi)")
    print("v = -A w sin(w t + phi)")
    print("a = -A w^2 cos(w t + phi)")

    A = num("A amplitude m:")
    w = num("w rad/s:")
    t = num("t time s:")
    ph = num("phi start deg:")

    if None in [A, w, t, ph]:
        print("missing value(s)")
        pause()
        return

    ph = math.radians(ph)
    p = w * t + ph
    q = {"A": A, "w": w, "t": t, "phi": ph, "p": p}

    print("Angle p, phi in radians")
    solve("p=w*t+phi", q, p, "rad")
    solve("x=A*cos(p)", q, A * math.cos(p), "m")
    pause()
    solve("v=-A*w*sin(p)", q, -A * w * math.sin(p), "m/s")
    solve("a=-A*w^2*cos(p)", q, -A * w * w * math.cos(p), "m/s^2")
    pause()

# ---------- HARMONICS ----------
def harmonics():
    print("Standing waves")
    print("1 string/open: f=n v/(2L)")
    print("2 one end shut: f=n v/(4L)")

    c = input(">")
    if c != "1" and c != "2":
        return

    L = num("L length m:")
    v = num("v wave speed m/s:")
    n = num("How many harmonics:")

    if None in [L, v, n] or n < 1:
        print("missing value(s)")
        pause()
        return

    try:
        if c == "1":
            eq = "f=n*v/(2*L)"
            d = 2
            s = 1
        else:
            print("Only odd n fit")
            eq = "f=n*v/(4*L)"
            d = 4
            s = 2
        k = 1
        solve(eq, {"n": k, "v": v, "L": L}, k * v / (d * L), "Hz")
        for i in range(int(n) - 1):
            k += s
            show("n=" + str(k) + ": f", k * v / (d * L), "Hz")
            if i % 6 == 5:
                pause()
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

menu()
