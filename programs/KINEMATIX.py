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

def bad0():
    print("undefined (div by 0)")

# -------- MENU --------
def menu():
    while True:
        print("\nPHYSIX: KINEMATIX")
        print("1 Kinematics")
        print("2 Projectile")
        print("3 Force")
        print("4 Energy")
        print("5 Momentum")
        print("6 Circular")
        print("7 Extra Ref")
        print("0 Quit")

        c = input(">")

        if c == "1":
            kin()
        elif c == "2":
            proj()
        elif c == "3":
            force()
        elif c == "4":
            energy()
        elif c == "5":
            mom()
        elif c == "6":
            circ()
        elif c == "7":
            ref()
        elif c == "0":
            break

# -------- KINEMATICS --------
def kin():
    while True:
        print("\nKINEMATICS (constant a)")
        print("1 v = v0 + a t")
        print("2 x = v0 t + 1/2 a t^2")
        print("3 v^2 = v0^2 + 2 a x")
        print("0 back")

        c = input(">")

        if c == "1":
            kin1()
        elif c == "2":
            kin2()
        elif c == "3":
            kin3()
        elif c == "0":
            break

def kin1():
    print("v = v0 + a t")
    print("Leave the unknown blank")

    v0 = num("v0 start m/s:")
    v = num("v final m/s:")
    a = num("a accel m/s^2:")
    t = num("t time s:")
    q = {"v0": v0, "v": v, "a": a, "t": t}

    if [v0, v, a, t].count(None) != 1:
        print("Need exactly 3 values")
        pause()
        return

    try:
        if v is None:
            solve("v=v0+a*t", q, v0 + a * t, "m/s")
        elif v0 is None:
            solve("v0=v-a*t", q, v - a * t, "m/s")
        elif a is None:
            solve("a=(v-v0)/t", q, (v - v0) / t, "m/s^2")
        elif t is None:
            solve("t=(v-v0)/a", q, (v - v0) / a, "s")
    except ZeroDivisionError:
        bad0()

    pause()

def kin2():
    print("x = v0 t + 1/2 a t^2")
    print("Leave the unknown blank")

    x = num("x displacement m:")
    v0 = num("v0 start m/s:")
    a = num("a accel m/s^2:")
    t = num("t time s:")
    q = {"x": x, "v0": v0, "a": a, "t": t}

    if [x, v0, a, t].count(None) != 1:
        print("Need exactly 3 values")
        pause()
        return

    try:
        if x is None:
            solve("x=v0*t+0.5*a*t^2", q, v0 * t + 0.5 * a * t * t, "m")
        elif v0 is None:
            solve("v0=(x-0.5*a*t^2)/t", q, (x - 0.5 * a * t * t) / t, "m/s")
        elif a is None:
            solve("a=2*(x-v0*t)/t^2", q, 2 * (x - v0 * t) / (t * t), "m/s^2")
        elif a == 0:
            if x / v0 < 0:
                print("no real solution")
            else:
                solve("t=x/v0", q, x / v0, "s")
        else:
            disc = v0 * v0 + 2 * a * x
            solve("D=v0^2+2*a*x", q, disc, "")
            if disc < 0:
                print("D<0: no real solution")
            else:
                q["D"] = disc
                line("4) t=(-v0+-sqrt(D))/a")
                line("5) " + plug("t=(-v0+-sqrt(D))/a", q))
                sq = math.sqrt(disc)
                good = []
                for k in ((-v0 + sq) / a, (-v0 - sq) / a):
                    k = round(k, 4)
                    if k >= 0 and k not in good:
                        good.append(k)
                good.sort()
                if not good:
                    print("both t<0: no solution")
                for k in good:
                    show("6) t", k, "s")
                if len(good) == 2:
                    print("Both work: it passes x")
                    print("twice. Pick the one asked.")
    except ZeroDivisionError:
        bad0()

    pause()

def kin3():
    print("v^2 = v0^2 + 2 a x")
    print("Leave the unknown blank")

    v = num("v final m/s:")
    v0 = num("v0 start m/s:")
    a = num("a accel m/s^2:")
    x = num("x displacement m:")
    q = {"v": v, "v0": v0, "a": a, "x": x}

    if [v, v0, a, x].count(None) != 1:
        print("Need exactly 3 values")
        pause()
        return

    try:
        if v is None or v0 is None:
            if v is None:
                eq = "v=sqrt(v0^2+2*a*x)"
                disc = v0 * v0 + 2 * a * x
            else:
                eq = "v0=sqrt(v^2-2*a*x)"
                disc = v * v - 2 * a * x
            if disc < 0:
                print("no real solution")
            else:
                solve(eq, q, math.sqrt(disc), "m/s")
                print("(use - if moving in the")
                print("negative direction)")
        elif a is None:
            solve("a=(v^2-v0^2)/(2*x)", q, (v * v - v0 * v0) / (2 * x), "m/s^2")
        elif x is None:
            solve("x=(v^2-v0^2)/(2*a)", q, (v * v - v0 * v0) / (2 * a), "m")
    except ZeroDivisionError:
        bad0()

    pause()

# -------- PROJECTILE --------
def proj():
    print("PROJECTILE")
    print("Lands at launch height")

    v0 = num("v0 launch m/s:")
    theta = num("th angle deg:")

    if v0 is None or theta is None:
        print("missing value(s)")
        pause()
        return

    th = math.radians(theta)
    q = {"v0": v0, "th": theta, "g": G}
    s = round(math.sin(th), 10)
    s2 = round(math.sin(2 * th), 10)

    print("Time in air")
    solve("t=2*v0*sin(th)/g", q, 2 * v0 * s / G, "s")
    pause()
    print("Range")
    solve("R=v0^2*sin(2*th)/g", q, v0 * v0 * s2 / G, "m")
    pause()
    print("Max height")
    solve("h=(v0*sin(th))^2/(2*g)", q, (v0 * s) ** 2 / (2 * G), "m")

    pause()

# -------- FORCE --------
def force():
    while True:
        print("\nFORCE")
        print("1 F = m a")
        print("2 W = m g")
        print("3 f = mu N")
        print("0 back")

        c = input(">")

        if c == "1":
            force1()
        elif c == "2":
            weight()
        elif c == "3":
            friction()
        elif c == "0":
            break

def force1():
    print("F = m a")

    F = num("F net force N:")
    m = num("m mass kg:")
    a = num("a accel m/s^2:")
    q = {"F": F, "m": m, "a": a}

    try:
        if [F, m, a].count(None) != 1:
            print("Need exactly 2 values")
        elif F is None:
            solve("F=m*a", q, m * a, "N")
        elif m is None:
            solve("m=F/a", q, F / a, "kg")
        else:
            solve("a=F/m", q, F / m, "m/s^2")
    except ZeroDivisionError:
        bad0()

    pause()

def weight():
    print("W = m g")

    W = num("W weight N:")
    m = num("m mass kg:")
    q = {"W": W, "m": m, "g": G}

    if [W, m].count(None) != 1:
        print("Need exactly 1 value")
    elif W is None:
        solve("W=m*g", q, m * G, "N")
    else:
        solve("m=W/g", q, W / G, "kg")

    pause()

def friction():
    print("f = mu N")

    f = num("f friction N:")
    mu = num("mu coefficient:")
    N = num("N normal force N:")
    q = {"f": f, "mu": mu, "N": N}

    try:
        if [f, mu, N].count(None) != 1:
            print("Need exactly 2 values")
        elif f is None:
            solve("f=mu*N", q, mu * N, "N")
        elif mu is None:
            solve("mu=f/N", q, f / N, "")
        else:
            solve("N=f/mu", q, f / mu, "N")
    except ZeroDivisionError:
        bad0()

    pause()

# -------- ENERGY --------
def energy():
    while True:
        print("\nENERGY")
        print("1 v = sqrt(2 g h) (drop)")
        print("2 KE = 1/2 m v^2")
        print("3 PE = m g h")
        print("4 W = F d cos(th)")
        print("0 back")

        c = input(">")

        if c == "1":
            freefall()
        elif c == "2":
            kinetic()
        elif c == "3":
            potential()
        elif c == "4":
            work()
        elif c == "0":
            break

def freefall():
    print("From rest: mgh = 1/2 mv^2")

    h = num("h height m:")

    if h is None:
        print("missing value(s)")
    elif h < 0:
        print("no real solution")
    else:
        solve("v=sqrt(2*g*h)", {"g": G, "h": h}, math.sqrt(2 * G * h), "m/s")

    pause()

def kinetic():
    print("KE = 1/2 m v^2")

    KE = num("KE energy J:")
    m = num("m mass kg:")
    v = num("v speed m/s:")
    q = {"KE": KE, "m": m, "v": v}

    try:
        if [KE, m, v].count(None) != 1:
            print("Need exactly 2 values")
        elif KE is None:
            solve("KE=0.5*m*v^2", q, 0.5 * m * v * v, "J")
        elif m is None:
            solve("m=2*KE/v^2", q, 2 * KE / (v * v), "kg")
        else:
            val = 2 * KE / m
            if val < 0:
                print("no real solution")
            else:
                solve("v=sqrt(2*KE/m)", q, math.sqrt(val), "m/s")
    except ZeroDivisionError:
        bad0()

    pause()

def potential():
    print("PE = m g h")

    PE = num("PE energy J:")
    m = num("m mass kg:")
    h = num("h height m:")
    q = {"PE": PE, "m": m, "h": h, "g": G}

    try:
        if [PE, m, h].count(None) != 1:
            print("Need exactly 2 values")
        elif PE is None:
            solve("PE=m*g*h", q, m * G * h, "J")
        elif m is None:
            solve("m=PE/(g*h)", q, PE / (G * h), "kg")
        else:
            solve("h=PE/(m*g)", q, PE / (m * G), "m")
    except ZeroDivisionError:
        bad0()

    pause()

def work():
    print("W = F d cos(th)")
    print("th: between F and motion")

    W = num("W work J:")
    F = num("F force N:")
    d = num("d distance m:")
    theta = num("th deg (blank=0):")

    if theta is None:
        theta = 0.0
    c = round(math.cos(math.radians(theta)), 10)
    q = {"W": W, "F": F, "d": d, "th": theta}

    try:
        if [W, F, d].count(None) != 1:
            print("Need exactly 2 of W, F, d")
        elif W is None:
            solve("W=F*d*cos(th)", q, F * d * c, "J")
        elif F is None:
            solve("F=W/(d*cos(th))", q, W / (d * c), "N")
        else:
            solve("d=W/(F*cos(th))", q, W / (F * c), "m")
    except ZeroDivisionError:
        bad0()

    pause()

# -------- MOMENTUM --------
def mom():
    while True:
        print("\nMOMENTUM")
        print("1 Collision (stick)")
        print("2 J = F t = m dv")
        print("0 back")

        c = input(">")

        if c == "1":
            collision()
        elif c == "2":
            impulse()
        elif c == "0":
            break

def collision():
    print("m1 v1+m2 v2 = (m1+m2) vf")
    print("Leave the unknown blank")

    m1 = num("m1 kg:")
    v1 = num("v1 m/s:")
    m2 = num("m2 kg:")
    v2 = num("v2 m/s:")
    vf = num("vf after m/s:")
    q = {"m1": m1, "v1": v1, "m2": m2, "v2": v2, "vf": vf}

    try:
        if [m1, v1, m2, v2, vf].count(None) != 1:
            print("Need 4 values, 1 blank")
        elif vf is None:
            solve("vf=(m1*v1+m2*v2)/(m1+m2)", q, (m1 * v1 + m2 * v2) / (m1 + m2), "m/s")
        elif v1 is None:
            solve("v1=((m1+m2)*vf-m2*v2)/m1", q, ((m1 + m2) * vf - m2 * v2) / m1, "m/s")
        elif v2 is None:
            solve("v2=((m1+m2)*vf-m1*v1)/m2", q, ((m1 + m2) * vf - m1 * v1) / m2, "m/s")
        elif m1 is None:
            solve("m1=m2*(v2-vf)/(vf-v1)", q, m2 * (v2 - vf) / (vf - v1), "kg")
        else:
            solve("m2=m1*(v1-vf)/(vf-v2)", q, m1 * (v1 - vf) / (vf - v2), "kg")
    except ZeroDivisionError:
        bad0()

    pause()

def impulse():
    print("J = F t = m dv")
    print("Fill in what you know")

    J = num("J impulse N s:")
    F = num("F avg force N:")
    t = num("t time s:")
    m = num("m mass kg:")
    dv = num("dv change in v m/s:")
    q = {"J": J, "F": F, "t": t, "m": m, "dv": dv}

    try:
        if J is None:
            if F is not None and t is not None:
                J = F * t
                solve("J=F*t", q, J, "N s")
            elif m is not None and dv is not None:
                J = m * dv
                solve("J=m*dv", q, J, "N s")
            q["J"] = J
        if J is None:
            print("Need J, or F and t,")
            print("or m and dv")
        else:
            if F is None and t is not None:
                solve("F=J/t", q, J / t, "N")
            elif t is None and F is not None:
                solve("t=J/F", q, J / F, "s")
            if m is None and dv is not None:
                solve("m=J/dv", q, J / dv, "kg")
            elif dv is None and m is not None:
                solve("dv=J/m", q, J / m, "m/s")
    except ZeroDivisionError:
        bad0()

    pause()

# -------- CIRCULAR --------
def circ():
    print("CIRCULAR MOTION")
    print("a points to the center")

    r = num("r radius m:")
    v = num("v m/s (blank: use T):")
    T = num("T period s:") if v is None else None
    m = num("m kg (blank: skip F):")
    q = {"r": r, "v": v, "T": T, "m": m}

    if r is None or (v is None and T is None):
        print("missing value(s)")
        pause()
        return

    try:
        if v is None:
            v = 2 * math.pi * r / T
            solve("v=2*pi*r/T", q, v, "m/s")
            q["v"] = v
        solve("a=v^2/r", q, v * v / r, "m/s^2")
        if m is not None:
            solve("F=m*v^2/r", q, m * v * v / r, "N")
    except ZeroDivisionError:
        bad0()

    pause()

# -------- EXTRA FORMULAS --------
def ref():
    print("Incline, sliding down:")
    print("a=g(sin(th)-mu cos(th))")
    print("Rolling, no slipping:")
    print("v = r w,  a = r alpha")
    print("Orbit: Fgrav = m v^2/r")
    pause()
    print("Torque: tau = r F sin(th)")
    print("Pendulum: T=2pi sqrt(L/g)")
    print("Spring: T=2pi sqrt(m/k)")
    print("Spring force: F = -k x")
    print("Drop: m g h = 1/2 m v^2")
    pause()

menu()
