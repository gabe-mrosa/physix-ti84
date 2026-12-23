import math

W = 26  # screen width

def pause():
    input("[enter] ")

# menu: items are (label, function) or (label, submenu)
def pick(title, items):
    while True:
        print("\n" + title)
        for i in range(len(items)):
            print(str(i + 1) + " " + items[i][0])
        print("0 back")
        c = input(">")
        if c == "0":
            return
        if c.isdigit() and int(c) <= len(items):
            name, go = items[int(c) - 1]
            if type(go) is list:
                pick(name, go)
                continue
            print("\n" + name)
            try:
                go()
            except ZeroDivisionError:
                print("undefined (div by 0)")
            pause()

def num(t):
    while True:
        s = input(t)
        if not s.strip():
            return None
        try:
            return float(s)
        except ValueError:
            print("not a number")

def one_blank(vals):
    if vals.count(None) == 1:
        return True
    print("Leave exactly 1 blank")
    return False

def missing(vals):
    if None in vals:
        print("missing value(s)")
        return True
    return False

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

# lets you work it out before the answer shows
def try_it():
    input("Try it, then [enter] ")

# 1) equation 2) numbers in 3) answer
def solve(eq, q, v, u):
    line("1) " + eq)
    line("2) " + plug(eq, q))
    try_it()
    show("3) " + eq[:eq.find("=")], v, u)

def spring():
    print("T: time for one cycle")
    m = num("m mass kg:")
    k = num("k spring N/m:")
    A = num("A amp m (blank=skip):")
    if missing([m, k]):
        return
    if m <= 0 or k <= 0:
        print("m and k must be > 0")
        return
    w = math.sqrt(k / m)
    T = 2 * math.pi / w
    q = {"m": m, "k": k, "A": A, "T": T, "w": w}
    solve("T=2*pi*sqrt(m/k)", q, T, "s")
    solve("f=1/T", q, 1 / T, "Hz")
    solve("w=sqrt(k/m)", q, w, "rad/s")
    if A is not None:
        print("Fastest at the middle")
        solve("vmax=w*A", q, w * A, "m/s")
        print("Most accel at the ends")
        solve("amax=w^2*A", q, w * w * A, "m/s^2")

def pendulum():
    print("Small swings only")
    L = num("L length m:")
    T = num("T period s:")
    q = {"L": L, "T": T, "g": 9.8}
    if not one_blank([L, T]):
        return
    if (L or T or 0) <= 0:
        print("must be > 0")
    elif T is None:
        T = 2 * math.pi * math.sqrt(L / 9.8)
        solve("T=2*pi*sqrt(L/g)", q, T, "s")
        q["T"] = T
        solve("f=1/T", q, 1 / T, "Hz")
    else:
        solve("L=g*(T/(2*pi))^2", q, 9.8 * (T / (2 * math.pi)) ** 2, "m")

def shm():
    print("v = -A w sin(w t + phi)")
    print("a = -A w^2 cos(w t + phi)")
    A = num("A amplitude m:")
    w = num("w rad/s:")
    t = num("t time s:")
    phi = num("phi start deg:")
    if missing([A, w, t, phi]):
        return
    phi = math.radians(phi)
    p = w * t + phi
    q = {"A": A, "w": w, "t": t, "phi": phi, "p": p}
    print("Angle p, phi in radians")
    solve("p=w*t+phi", q, p, "rad")
    solve("x=A*cos(p)", q, A * math.cos(p), "m")
    solve("v=-A*w*sin(p)", q, -A * w * math.sin(p), "m/s")
    solve("a=-A*w^2*cos(p)", q, -A * w * w * math.cos(p), "m/s^2")

# n goes up by step; d is the 2 or 4 under v
def harmonics(eq, d, step):
    L = num("L length m:")
    v = num("v wave speed m/s:")
    count = num("How many harmonics:")
    if missing([L, v, count]):
        return
    solve(eq, {"n": 1, "v": v, "L": L}, v / (d * L), "Hz")
    n = 1
    for i in range(int(count) - 1):
        n += step
        show("n=" + str(n) + ": f", n * v / (d * L), "Hz")
        if i % 6 == 5:
            pause()

def open_open():
    harmonics("f=n*v/(2*L)", 2, 1)

def one_shut():
    print("Only odd n fit")
    harmonics("f=n*v/(4*L)", 4, 2)

print("Study aid: try each step")
print("yourself, then check it")
pick("PHYSIX: HARMONIX", [
    ("Spring", spring),
    ("T = 2pi sqrt(L/g)", pendulum),
    ("x = A cos(w t + phi)", shm),
    ("Standing waves", [
        ("string/open: f=nv/(2L)", open_open),
        ("one end shut: f=nv/(4L)", one_shut)])])
