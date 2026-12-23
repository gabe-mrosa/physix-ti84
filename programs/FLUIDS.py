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

# same, for a square root
def solve_root(eq, q, val, u):
    if val < 0:
        print("no real solution")
    else:
        solve(eq, q, math.sqrt(val), u)

G = 9.8

def press_area():
    F = num("F force N:")
    A = num("A area m^2:")
    if not missing([F, A]):
        solve("P=F/A", {"F": F, "A": A}, F / A, "Pa")

def press_depth():
    print("P0: pressure at surface")
    print("(open air = 101325 Pa)")
    P0 = num("P0 Pa:")
    rho = num("rho density kg/m^3:")
    h = num("h depth m:")
    if missing([P0, rho, h]):
        return
    P = P0 + rho * G * h
    solve("P=P0+rho*g*h", {"P0": P0, "rho": rho, "g": G, "h": h}, P, "Pa")
    show("P", P / 101325, "atm")

def buoyancy():
    print("Fb = weight of the fluid")
    print("pushed aside")
    rho = num("rho fluid kg/m^3:")
    V = num("V under fluid m^3:")
    m = num("m kg (blank=skip):")
    if missing([rho, V]):
        return
    Fb = rho * V * G
    q = {"rho": rho, "V": V, "g": G, "m": m, "Fb": Fb}
    solve("Fb=rho*V*g", q, Fb, "N")
    if m is None:
        return
    F = m * G - Fb
    solve("Fnet=m*g-Fb", q, F, "N")
    if F > 0:
        print("+ is down: it sinks")
    elif F < 0:
        print("- is up: it rises")
    else:
        print("0: neutral, it stays")

def continuity():
    print("Narrow pipe = faster flow")
    A1 = num("A1 area m^2:")
    v1 = num("v1 m/s:")
    A2 = num("A2 area m^2:")
    v2 = num("v2 m/s:")
    q = {"A1": A1, "v1": v1, "A2": A2, "v2": v2}
    if not one_blank([A1, v1, A2, v2]):
        return
    Q = A2 * v2 if None in [A1, v1] else A1 * v1
    if v2 is None:
        solve("v2=A1*v1/A2", q, Q / A2, "m/s")
    elif v1 is None:
        solve("v1=A2*v2/A1", q, Q / A1, "m/s")
    elif A1 is None:
        solve("A1=A2*v2/v1", q, Q / v1, "m^2")
    else:
        solve("A2=A1*v1/v2", q, Q / v2, "m^2")
    show("Flow rate Q", Q, "m^3/s")

def bernoulli():
    print("P + 1/2 rho v^2 + rho g h")
    print("is the same at 1 and 2")
    rho = num("rho density kg/m^3:")
    P1 = num("P1 Pa:")
    v1 = num("v1 m/s:")
    h1 = num("h1 height m:")
    P2 = num("P2 Pa:")
    v2 = num("v2 m/s:")
    h2 = num("h2 height m:")
    q = {"rho": rho, "P1": P1, "v1": v1, "h1": h1,
         "P2": P2, "v2": v2, "h2": h2, "g": G}
    if missing([rho]) or not one_blank([P1, v1, h1, P2, v2, h2]):
        return
    if P1 is None:
        solve("P1=P2+0.5*rho*(v2^2-v1^2)+rho*g*(h2-h1)", q,
              P2 + 0.5 * rho * (v2 * v2 - v1 * v1) + rho * G * (h2 - h1), "Pa")
    elif P2 is None:
        solve("P2=P1+0.5*rho*(v1^2-v2^2)+rho*g*(h1-h2)", q,
              P1 + 0.5 * rho * (v1 * v1 - v2 * v2) + rho * G * (h1 - h2), "Pa")
    elif v1 is None:
        solve_root("v1=sqrt(v2^2+2*(P2-P1)/rho+2*g*(h2-h1))", q,
                   v2 * v2 + 2 * (P2 - P1) / rho + 2 * G * (h2 - h1), "m/s")
    elif v2 is None:
        solve_root("v2=sqrt(v1^2+2*(P1-P2)/rho+2*g*(h1-h2))", q,
                   v1 * v1 + 2 * (P1 - P2) / rho + 2 * G * (h1 - h2), "m/s")
    elif h1 is None:
        solve("h1=h2+(P2-P1)/(rho*g)+(v2^2-v1^2)/(2*g)", q,
              h2 + (P2 - P1) / (rho * G) + (v2 * v2 - v1 * v1) / (2 * G), "m")
    else:
        solve("h2=h1+(P1-P2)/(rho*g)+(v1^2-v2^2)/(2*g)", q,
              h1 + (P1 - P2) / (rho * G) + (v1 * v1 - v2 * v2) / (2 * G), "m")

def waves():
    v = num("v speed m/s:")
    f = num("f frequency Hz:")
    lam = num("lam wavelength m:")
    q = {"v": v, "f": f, "lam": lam}
    if not one_blank([v, f, lam]):
        return
    if v is None:
        solve("v=f*lam", q, f * lam, "m/s")
    elif f is None:
        f = v / lam
        solve("f=v/lam", q, f, "Hz")
        q["f"] = f
    else:
        solve("lam=v/f", q, v / f, "m")
    solve("T=1/f", q, 1 / f, "s")

print("Study aid: try each step")
print("yourself, then check it")
pick("PHYSIX: FLUIDS", [
    ("Pressure", [
        ("P = F / A", press_area),
        ("P = P0 + rho g h", press_depth)]),
    ("Buoyancy: Fb = rho V g", buoyancy),
    ("Continuity: A1 v1=A2 v2", continuity),
    ("Bernoulli", bernoulli),
    ("Waves: v = f lam", waves)])
