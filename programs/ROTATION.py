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

def bad0():
    print("undefined (div by 0)")

# ---------- MENU ----------
def menu():
    while True:
        print("\nPHYSIX: ROTATION")
        print("1 Angular Kinematics")
        print("2 Rotational Quantities")
        print("0 Quit")

        c = input(">")

        if c == "1":
            angular()
        elif c == "2":
            rotational()
        elif c == "0":
            break

# ---------- ANGULAR KINEMATICS ----------
def angular():
    while True:
        print("\nANGULAR (constant a)")
        print("1 w = w0 + a t")
        print("2 th = w0 t + 1/2 a t^2")
        print("3 w^2 = w0^2 + 2 a th")
        print("0 back")

        c = input(">")

        if c == "1":
            ang1()
        elif c == "2":
            ang2()
        elif c == "3":
            ang3()
        elif c == "0":
            break

def ang1():
    print("w = w0 + a t")
    print("Leave the unknown blank")

    w0 = num("w0 start rad/s:")
    w = num("w final rad/s:")
    a = num("a rad/s^2:")
    t = num("t time s:")
    q = {"w0": w0, "w": w, "a": a, "t": t}

    if [w0, w, a, t].count(None) != 1:
        print("Need exactly 3 values")
        pause()
        return

    try:
        if w is None:
            solve("w=w0+a*t", q, w0 + a * t, "rad/s")
        elif w0 is None:
            solve("w0=w-a*t", q, w - a * t, "rad/s")
        elif a is None:
            solve("a=(w-w0)/t", q, (w - w0) / t, "rad/s^2")
        elif t is None:
            solve("t=(w-w0)/a", q, (w - w0) / a, "s")
    except ZeroDivisionError:
        bad0()

    pause()

def ang2():
    print("th = w0 t + 1/2 a t^2")
    print("Leave the unknown blank")

    th = num("th turned rad:")
    w0 = num("w0 start rad/s:")
    a = num("a rad/s^2:")
    t = num("t time s:")
    q = {"th": th, "w0": w0, "a": a, "t": t}

    if [th, w0, a, t].count(None) != 1:
        print("Need exactly 3 values")
        pause()
        return

    try:
        if th is None:
            solve("th=w0*t+0.5*a*t^2", q, w0 * t + 0.5 * a * t * t, "rad")
        elif w0 is None:
            solve("w0=(th-0.5*a*t^2)/t", q, (th - 0.5 * a * t * t) / t, "rad/s")
        elif a is None:
            solve("a=2*(th-w0*t)/t^2", q, 2 * (th - w0 * t) / (t * t), "rad/s^2")
        elif a == 0:
            if th / w0 < 0:
                print("no real solution")
            else:
                solve("t=th/w0", q, th / w0, "s")
        else:
            disc = w0 * w0 + 2 * a * th
            solve("D=w0^2+2*a*th", q, disc, "")
            if disc < 0:
                print("D<0: no real solution")
            else:
                q["D"] = disc
                line("4) t=(-w0+-sqrt(D))/a")
                line("5) " + plug("t=(-w0+-sqrt(D))/a", q))
                sq = math.sqrt(disc)
                good = []
                for k in ((-w0 + sq) / a, (-w0 - sq) / a):
                    k = round(k, 4)
                    if k >= 0 and k not in good:
                        good.append(k)
                good.sort()
                if not good:
                    print("both t<0: no solution")
                for k in good:
                    show("6) t", k, "s")
                if len(good) == 2:
                    print("Both work: it passes th")
                    print("twice. Pick the one asked.")
    except ZeroDivisionError:
        bad0()

    pause()

def ang3():
    print("w^2 = w0^2 + 2 a th")
    print("Leave the unknown blank")

    w = num("w final rad/s:")
    w0 = num("w0 start rad/s:")
    a = num("a rad/s^2:")
    th = num("th turned rad:")
    q = {"w": w, "w0": w0, "a": a, "th": th}

    if [w, w0, a, th].count(None) != 1:
        print("Need exactly 3 values")
        pause()
        return

    try:
        if w is None or w0 is None:
            if w is None:
                eq = "w=sqrt(w0^2+2*a*th)"
                disc = w0 * w0 + 2 * a * th
            else:
                eq = "w0=sqrt(w^2-2*a*th)"
                disc = w * w - 2 * a * th
            if disc < 0:
                print("no real solution")
            else:
                solve(eq, q, math.sqrt(disc), "rad/s")
                print("(use - if spinning the")
                print("negative way)")
        elif a is None:
            solve("a=(w^2-w0^2)/(2*th)", q, (w * w - w0 * w0) / (2 * th), "rad/s^2")
        elif th is None:
            solve("th=(w^2-w0^2)/(2*a)", q, (w * w - w0 * w0) / (2 * a), "rad")
    except ZeroDivisionError:
        bad0()

    pause()

# ---------- ROTATIONAL ----------
def rotational():
    while True:
        print("\nROTATIONAL QUANTITIES")
        print("1 KE = 1/2 I w^2")
        print("2 L = I w")
        print("3 I = m r^2")
        print("4 v = r w (rolling)")
        print("0 back")

        c = input(">")

        if c == "1":
            rot_ke()
        elif c == "2":
            rot_L()
        elif c == "3":
            rot_I()
        elif c == "4":
            rot_v()
        elif c == "0":
            break

def rot_ke():
    print("KE = 1/2 I w^2")

    KE = num("KE energy J:")
    I = num("I inertia kg m^2:")
    w = num("w rad/s:")
    q = {"KE": KE, "I": I, "w": w}

    try:
        if [KE, I, w].count(None) != 1:
            print("Need exactly 2 values")
        elif KE is None:
            solve("KE=0.5*I*w^2", q, 0.5 * I * w * w, "J")
        elif I is None:
            solve("I=2*KE/w^2", q, 2 * KE / (w * w), "kg m^2")
        else:
            val = 2 * KE / I
            if val < 0:
                print("no real solution")
            else:
                solve("w=sqrt(2*KE/I)", q, math.sqrt(val), "rad/s")
    except ZeroDivisionError:
        bad0()

    pause()

def rot_L():
    print("L = I w")

    L = num("L ang. mom. kg m^2/s:")
    I = num("I inertia kg m^2:")
    w = num("w rad/s:")
    q = {"L": L, "I": I, "w": w}

    try:
        if [L, I, w].count(None) != 1:
            print("Need exactly 2 values")
        elif L is None:
            solve("L=I*w", q, I * w, "kg m^2/s")
        elif I is None:
            solve("I=L/w", q, L / w, "kg m^2")
        else:
            solve("w=L/I", q, L / I, "rad/s")
    except ZeroDivisionError:
        bad0()

    pause()

def rot_I():
    print("I = m r^2")
    print("(point mass or thin hoop)")

    I = num("I inertia kg m^2:")
    m = num("m mass kg:")
    r = num("r radius m:")
    q = {"I": I, "m": m, "r": r}

    try:
        if [I, m, r].count(None) != 1:
            print("Need exactly 2 values")
        elif I is None:
            solve("I=m*r^2", q, m * r * r, "kg m^2")
        elif m is None:
            solve("m=I/r^2", q, I / (r * r), "kg")
        else:
            val = I / m
            if val < 0:
                print("no real solution")
            else:
                solve("r=sqrt(I/m)", q, math.sqrt(val), "m")
    except ZeroDivisionError:
        bad0()

    pause()

def rot_v():
    print("v = r w (no slipping)")

    v = num("v speed m/s:")
    r = num("r radius m:")
    w = num("w rad/s:")
    q = {"v": v, "r": r, "w": w}

    try:
        if [v, r, w].count(None) != 1:
            print("Need exactly 2 values")
        elif v is None:
            solve("v=r*w", q, r * w, "m/s")
        elif r is None:
            solve("r=v/w", q, v / w, "m")
        else:
            solve("w=v/r", q, v / r, "rad/s")
    except ZeroDivisionError:
        bad0()

    pause()

menu()
