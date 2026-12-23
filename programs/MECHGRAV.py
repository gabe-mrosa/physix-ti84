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

G = 6.674e-11

def momentum():
    m = num("m mass kg:")
    v = num("v velocity m/s:")
    if not missing([m, v]):
        solve("p=m*v", {"m": m, "v": v}, m * v, "kg m/s")

def impulse():
    F = num("F avg force N:")
    t = num("t time s:")
    if not missing([F, t]):
        solve("J=F*t", {"F": F, "t": t}, F * t, "N s")

def dp():
    m = num("m mass kg:")
    v1 = num("v1 before m/s:")
    v2 = num("v2 after m/s:")
    if not missing([m, v1, v2]):
        solve("dp=m*(v2-v1)", {"m": m, "v1": v1, "v2": v2}, m * (v2 - v1), "N s")
        print("dp = impulse J")

def ask_collision():
    print("Left is negative")
    return (num("m1 kg:"), num("m2 kg:"),
            num("v1 before m/s:"), num("v2 before m/s:"))

def elastic():
    m1, m2, v1, v2 = ask_collision()
    if missing([m1, m2, v1, v2]):
        return
    q = {"m1": m1, "m2": m2, "v1": v1, "v2": v2}
    solve("v1f=((m1-m2)*v1+2*m2*v2)/(m1+m2)", q,
          ((m1 - m2) * v1 + 2 * m2 * v2) / (m1 + m2), "m/s")
    solve("v2f=((m2-m1)*v2+2*m1*v1)/(m1+m2)", q,
          ((m2 - m1) * v2 + 2 * m1 * v1) / (m1 + m2), "m/s")

def stick():
    m1, m2, v1, v2 = ask_collision()
    if missing([m1, m2, v1, v2]):
        return
    q = {"m1": m1, "m2": m2, "v1": v1, "v2": v2}
    solve("vf=(m1*v1+m2*v2)/(m1+m2)", q,
          (m1 * v1 + m2 * v2) / (m1 + m2), "m/s")

def center_accel():
    v = num("v speed m/s:")
    r = num("r radius m:")
    if not missing([v, r]):
        solve("a=v^2/r", {"v": v, "r": r}, v * v / r, "m/s^2")

def period():
    r = num("r radius m:")
    v = num("v speed m/s:")
    if not missing([r, v]):
        solve("T=2*pi*r/v", {"r": r, "v": v}, 2 * math.pi * r / v, "s")

def speed():
    r = num("r radius m:")
    T = num("T period s:")
    if not missing([r, T]):
        solve("v=2*pi*r/T", {"r": r, "T": T}, 2 * math.pi * r / T, "m/s")

def ang_speed():
    v = num("v speed m/s:")
    r = num("r radius m:")
    if not missing([v, r]):
        solve("w=v/r", {"v": v, "r": r}, v / r, "rad/s")

def grav_force():
    m1 = num("m1 kg:")
    m2 = num("m2 kg:")
    r = num("r between centers m:")
    if not missing([m1, m2, r]):
        solve("F=G*m1*m2/r^2", {"G": G, "m1": m1, "m2": m2, "r": r},
              G * m1 * m2 / (r * r), "N")

def surface_g():
    M = num("M planet kg:")
    R = num("R from center m:")
    if not missing([M, R]):
        solve("g=G*M/R^2", {"G": G, "M": M, "R": R}, G * M / (R * R), "m/s^2")

def orbit():
    M = num("M center mass kg:")
    r = num("r orbit radius m:")
    if missing([M, r]):
        return
    if M <= 0 or r <= 0:
        print("M and r must be > 0")
        return
    solve("T=2*pi*sqrt(r^3/(G*M))", {"G": G, "M": M, "r": r},
          2 * math.pi * math.sqrt(r ** 3 / (G * M)), "s")

def torque():
    print("th: between r and F")
    r = num("r from pivot m:")
    F = num("F force N:")
    th = num("th angle deg:")
    if not missing([r, F, th]):
        s = round(math.sin(math.radians(th)), 10)
        solve("tau=r*F*sin(th)", {"r": r, "F": F, "th": th}, r * F * s, "N m")

print("Study aid: try each step")
print("yourself, then check it")
pick("PHYSIX: MECHGRAV", [
    ("Momentum and Impulse", [
        ("p = m v", momentum),
        ("J = F t", impulse),
        ("dp = m (v2 - v1)", dp)]),
    ("Collisions", [
        ("Elastic (KE is kept)", elastic),
        ("Inelastic (they stick)", stick)]),
    ("Circular Motion", [
        ("a = v^2 / r (inward)", center_accel),
        ("T = 2 pi r / v", period),
        ("v = 2 pi r / T", speed),
        ("w = v / r", ang_speed)]),
    ("Gravitation", [
        ("F = G m1 m2 / r^2", grav_force),
        ("g = G M / R^2", surface_g),
        ("T = 2pi sqrt(r^3/(GM))", orbit)]),
    ("Torque: r F sin(th)", torque)])
