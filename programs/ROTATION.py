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
        return False
    solve(eq, q, math.sqrt(val), u)
    return True

# t from x = v0 t + 1/2 a t^2, names are the letters shown
def solve_time(names, q):
    x, v0 = names
    d, s, a = q[x], q[v0], q["a"]
    if a == 0:
        if d / s < 0:
            print("no real solution")
        else:
            solve("t=" + x + "/" + v0, q, d / s, "s")
        return
    D = s * s + 2 * a * d
    solve("D=" + v0 + "^2+2*a*" + x, q, D, "")
    if D < 0:
        print("D<0: no real solution")
        return
    q["D"] = D
    eq = "t=(-" + v0 + "+-sqrt(D))/a"
    line("4) " + eq)
    line("5) " + plug(eq, q))
    try_it()
    r = math.sqrt(D)
    good = []
    for t in ((-s + r) / a, (-s - r) / a):
        t = round(t, 4)
        if t >= 0 and t not in good:
            good.append(t)
    good.sort()
    for t in good:
        show("6) t", t, "s")
    if not good:
        print("both t<0: no solution")
    if len(good) == 2:
        print("Both work: it passes " + x)
        print("twice. Pick the one asked.")

def ang1():
    w0 = num("w0 start rad/s:")
    w = num("w final rad/s:")
    a = num("a rad/s^2:")
    t = num("t time s:")
    q = {"w0": w0, "w": w, "a": a, "t": t}
    if not one_blank([w0, w, a, t]):
        return
    if w is None:
        solve("w=w0+a*t", q, w0 + a * t, "rad/s")
    elif w0 is None:
        solve("w0=w-a*t", q, w - a * t, "rad/s")
    elif a is None:
        solve("a=(w-w0)/t", q, (w - w0) / t, "rad/s^2")
    else:
        solve("t=(w-w0)/a", q, (w - w0) / a, "s")

def ang2():
    th = num("th turned rad:")
    w0 = num("w0 start rad/s:")
    a = num("a rad/s^2:")
    t = num("t time s:")
    q = {"th": th, "w0": w0, "a": a, "t": t}
    if not one_blank([th, w0, a, t]):
        return
    if th is None:
        solve("th=w0*t+0.5*a*t^2", q, w0 * t + 0.5 * a * t * t, "rad")
    elif w0 is None:
        solve("w0=(th-0.5*a*t^2)/t", q, (th - 0.5 * a * t * t) / t, "rad/s")
    elif a is None:
        solve("a=2*(th-w0*t)/t^2", q, 2 * (th - w0 * t) / (t * t), "rad/s^2")
    else:
        solve_time(("th", "w0"), q)

def ang3():
    w = num("w final rad/s:")
    w0 = num("w0 start rad/s:")
    a = num("a rad/s^2:")
    th = num("th turned rad:")
    q = {"w": w, "w0": w0, "a": a, "th": th}
    if not one_blank([w, w0, a, th]):
        return
    if w is None:
        if solve_root("w=sqrt(w0^2+2*a*th)", q, w0 * w0 + 2 * a * th, "rad/s"):
            print("(- if spinning backward)")
    elif w0 is None:
        if solve_root("w0=sqrt(w^2-2*a*th)", q, w * w - 2 * a * th, "rad/s"):
            print("(- if spinning backward)")
    elif a is None:
        solve("a=(w^2-w0^2)/(2*th)", q, (w * w - w0 * w0) / (2 * th), "rad/s^2")
    else:
        solve("th=(w^2-w0^2)/(2*a)", q, (w * w - w0 * w0) / (2 * a), "rad")

def rot_ke():
    KE = num("KE energy J:")
    I = num("I inertia kg m^2:")
    w = num("w rad/s:")
    q = {"KE": KE, "I": I, "w": w}
    if not one_blank([KE, I, w]):
        return
    if KE is None:
        solve("KE=0.5*I*w^2", q, 0.5 * I * w * w, "J")
    elif I is None:
        solve("I=2*KE/w^2", q, 2 * KE / (w * w), "kg m^2")
    else:
        solve_root("w=sqrt(2*KE/I)", q, 2 * KE / I, "rad/s")

def rot_L():
    print("L: angular momentum")
    L = num("L kg m^2/s:")
    I = num("I inertia kg m^2:")
    w = num("w rad/s:")
    q = {"L": L, "I": I, "w": w}
    if not one_blank([L, I, w]):
        return
    if L is None:
        solve("L=I*w", q, I * w, "kg m^2/s")
    elif I is None:
        solve("I=L/w", q, L / w, "kg m^2")
    else:
        solve("w=L/I", q, L / I, "rad/s")

def rot_I():
    print("(point mass or thin hoop)")
    I = num("I inertia kg m^2:")
    m = num("m mass kg:")
    r = num("r radius m:")
    q = {"I": I, "m": m, "r": r}
    if not one_blank([I, m, r]):
        return
    if I is None:
        solve("I=m*r^2", q, m * r * r, "kg m^2")
    elif m is None:
        solve("m=I/r^2", q, I / (r * r), "kg")
    else:
        solve_root("r=sqrt(I/m)", q, I / m, "m")

def rot_v():
    v = num("v speed m/s:")
    r = num("r radius m:")
    w = num("w rad/s:")
    q = {"v": v, "r": r, "w": w}
    if not one_blank([v, r, w]):
        return
    if v is None:
        solve("v=r*w", q, r * w, "m/s")
    elif r is None:
        solve("r=v/w", q, v / w, "m")
    else:
        solve("w=v/r", q, v / r, "rad/s")

print("Study aid: try each step")
print("yourself, then check it")
pick("PHYSIX: ROTATION", [
    ("Angular Kinematics", [
        ("w = w0 + a t", ang1),
        ("th = w0 t + 1/2 a t^2", ang2),
        ("w^2 = w0^2 + 2 a th", ang3)]),
    ("Rotational Quantities", [
        ("KE = 1/2 I w^2", rot_ke),
        ("L = I w", rot_L),
        ("I = m r^2", rot_I),
        ("v = r w (no slipping)", rot_v)])])
