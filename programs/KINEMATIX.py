import math

G = 9.8

def pause():
    input("Enter")

def num(t):
    while True:
        s = input(t)
        if not s.strip():
            return None
        try:
            return float(s)
        except (ValueError, TypeError):
            print("bad")

def r3(x):
    return round(x, 3)

# -------- MENU --------
def menu():
    while True:
        print("\nPHY TOOL")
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
        print("\nKINEMATICS")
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

    v0 = num("v0:")
    v = num("v:")
    a = num("a:")
    t = num("t:")

    if [v0, v, a, t].count(None) != 1:
        print("Need exactly 3 values")
        pause()
        return

    try:
        if v is None:
            print("v =", r3(v0 + a * t))
        elif v0 is None:
            print("v0 =", r3(v - a * t))
        elif a is None:
            print("a =", r3((v - v0) / t))
        elif t is None:
            print("t =", r3((v - v0) / a))
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

def kin2():
    print("x = v0 t + 1/2 a t^2")

    x = num("x:")
    v0 = num("v0:")
    a = num("a:")
    t = num("t:")

    if [x, v0, a, t].count(None) != 1:
        print("Need exactly 3 values")
        pause()
        return

    try:
        if x is None:
            print("x =", r3(v0 * t + 0.5 * a * t * t))
        elif v0 is None:
            print("v0 =", r3((x - 0.5 * a * t * t) / t))
        elif a is None:
            print("a =", r3(2 * (x - v0 * t) / (t * t)))
        elif t is None:
            if a == 0:
                print("t =", r3(x / v0))
            else:
                disc = v0 * v0 + 2 * a * x
                if disc < 0:
                    print("no real solution")
                else:
                    sq = math.sqrt(disc)
                    t1 = (-v0 + sq) / a
                    t2 = (-v0 - sq) / a
                    good = [round(k, 3) for k in (t1, t2) if k >= 0]
                    if not good:
                        print("no real solution")
                    else:
                        print("t =", min(good))
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

def kin3():
    print("v^2 = v0^2 + 2 a x")

    v = num("v:")
    v0 = num("v0:")
    a = num("a:")
    x = num("x:")

    if [v, v0, a, x].count(None) != 1:
        print("Need exactly 3 values")
        pause()
        return

    try:
        if v is None:
            disc = v0 * v0 + 2 * a * x
            if disc < 0:
                print("no real solution")
            else:
                print("v =", r3(math.sqrt(disc)))
        elif v0 is None:
            disc = v * v - 2 * a * x
            if disc < 0:
                print("no real solution")
            else:
                print("v0 =", r3(math.sqrt(disc)))
        elif a is None:
            print("a =", r3((v * v - v0 * v0) / (2 * x)))
        elif x is None:
            print("x =", r3((v * v - v0 * v0) / (2 * a)))
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

# -------- PROJECTILE --------
def proj():
    print("t = 2 v0 sin(theta) / g")
    print("R = v0^2 sin(2 theta) / g")
    print("h = v0^2 sin^2(theta) / (2 g)")

    v0 = num("v0:")
    theta = num("theta (deg):")

    if v0 is None or theta is None:
        return

    th = math.radians(theta)

    t = 2 * v0 * math.sin(th) / G
    R = v0 * v0 * math.sin(2 * th) / G
    h = (v0 * v0 * (math.sin(th) ** 2)) / (2 * G)

    print("time =", r3(t))
    print("range =", r3(R))
    print("max height =", r3(h))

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

    F = num("F:")
    m = num("m:")
    a = num("a:")

    try:
        if F is None and m is not None and a is not None:
            print("F =", r3(m * a))
        elif m is None and F is not None and a is not None:
            print("m =", r3(F / a))
        elif a is None and F is not None and m is not None:
            print("a =", r3(F / m))
        else:
            print("Need exactly 2 values")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

def weight():
    print("W = m g")

    W = num("W:")
    m = num("m:")

    try:
        if W is None and m is not None:
            print("W =", r3(m * G))
        elif m is None and W is not None:
            print("m =", r3(W / G))
        else:
            print("Need exactly 1 value")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

def friction():
    print("f = mu N")

    f = num("f:")
    mu = num("mu:")
    N = num("N:")

    try:
        if f is None and mu is not None and N is not None:
            print("f =", r3(mu * N))
        elif mu is None and f is not None and N is not None:
            print("mu =", r3(f / N))
        elif N is None and f is not None and mu is not None:
            print("N =", r3(f / mu))
        else:
            print("Need exactly 2 values")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

# -------- ENERGY --------
def energy():
    while True:
        print("\nENERGY")
        print("1 v = sqrt(2 g h)  (free fall)")
        print("2 KE = 1/2 m v^2")
        print("3 PE = m g h")
        print("4 W = F d cos(theta)")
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
    print("v = sqrt(2 g h)")

    h = num("h:")

    if h is not None:
        if h < 0:
            print("no real solution")
        else:
            print("v =", r3(math.sqrt(2 * G * h)))

    pause()

def kinetic():
    print("KE = 1/2 m v^2")

    KE = num("KE:")
    m = num("m:")
    v = num("v:")

    try:
        if KE is None and m is not None and v is not None:
            print("KE =", r3(0.5 * m * v * v))
        elif m is None and KE is not None and v is not None:
            print("m =", r3(2 * KE / (v * v)))
        elif v is None and KE is not None and m is not None:
            val = 2 * KE / m
            if val < 0:
                print("no real solution")
            else:
                print("v =", r3(math.sqrt(val)))
        else:
            print("Need exactly 2 values")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

def potential():
    print("PE = m g h")

    PE = num("PE:")
    m = num("m:")
    h = num("h:")

    try:
        if PE is None and m is not None and h is not None:
            print("PE =", r3(m * G * h))
        elif m is None and PE is not None and h is not None:
            print("m =", r3(PE / (G * h)))
        elif h is None and PE is not None and m is not None:
            print("h =", r3(PE / (m * G)))
        else:
            print("Need exactly 2 values")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

def work():
    print("W = F d cos(theta)")

    W = num("W:")
    F = num("F:")
    d = num("d:")
    theta = num("theta (deg, blank=0):")

    th = 0.0 if theta is None else math.radians(theta)
    c = math.cos(th)

    try:
        if W is None and F is not None and d is not None:
            print("W =", r3(F * d * c))
        elif F is None and W is not None and d is not None:
            print("F =", r3(W / (d * c)))
        elif d is None and W is not None and F is not None:
            print("d =", r3(W / (F * c)))
        else:
            print("Need exactly 2 of W, F, d")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

# -------- MOMENTUM --------
def mom():
    while True:
        print("\nMOMENTUM")
        print("1 m1 v1 + m2 v2 = (m1+m2) vf")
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
    print("m1 v1 + m2 v2 = (m1 + m2) vf")

    m1 = num("m1:")
    v1 = num("v1:")
    m2 = num("m2:")
    v2 = num("v2:")
    vf = num("vf:")

    try:
        if vf is None and None not in [m1, v1, m2, v2]:
            print("vf =", r3((m1 * v1 + m2 * v2) / (m1 + m2)))
        elif v1 is None and vf is not None and None not in [m1, m2, v2]:
            print("v1 =", r3(((m1 + m2) * vf - m2 * v2) / m1))
        elif v2 is None and vf is not None and None not in [m1, m2, v1]:
            print("v2 =", r3(((m1 + m2) * vf - m1 * v1) / m2))
        elif m1 is None and vf is not None and None not in [v1, v2, m2]:
            print("m1 =", r3(m2 * (v2 - vf) / (vf - v1)))
        elif m2 is None and vf is not None and None not in [v1, v2, m1]:
            print("m2 =", r3(m1 * (v1 - vf) / (vf - v2)))
        else:
            print("Need 4 values with 1 blank")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

def impulse():
    print("J = F t = m dv")

    J = num("J:")
    F = num("F:")
    t = num("t:")
    m = num("m:")
    dv = num("delta v:")

    try:
        if J is None and F is not None and t is not None:
            print("J =", r3(F * t))
        elif J is None and m is not None and dv is not None:
            print("J =", r3(m * dv))
        elif F is None and J is not None and t is not None:
            print("F =", r3(J / t))
        elif t is None and J is not None and F is not None:
            print("t =", r3(J / F))
        elif m is None and J is not None and dv is not None:
            print("m =", r3(J / dv))
        elif dv is None and J is not None and m is not None:
            print("delta v =", r3(J / m))
        else:
            print("Enter F,t or m,dv or J with one unknown")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

# -------- CIRCULAR --------
def circ():
    print("a_c = v^2 / r")
    print("F_c = m v^2 / r")
    print("v = 2 pi r / T (blank v if using period)")

    v = num("v:")
    r = num("r:")
    m = num("m:")

    if r is None:
        return

    if v is None:
        T = num("T (period):")
        if T is None:
            return
        try:
            v = 2 * math.pi * r / T
        except ZeroDivisionError:
            print("undefined (div by 0)")
            pause()
            return
        print("v =", r3(v))

    try:
        ac = v * v / r
    except ZeroDivisionError:
        print("undefined (div by 0)")
        pause()
        return

    print("a_c =", r3(ac))

    if m is not None:
        print("F_c =", r3(m * ac))

    pause()

# -------- EXTRA FORMULAS --------
def ref():
    print("a incline = g(sin(theta) - mu cos(theta))")
    print("v^2 = v0^2 + 2ax")
    print("v = r w")
    print("a = r alpha")
    print("rolling: v = w r")
    print("energy: mgh = 1/2 m v^2")
    print("range: v^2 sin(2 theta) / g")
    print("F grav orbit = m v^2 / r")
    print("torque: tau = r F sin(theta)")
    print("pendulum period: T = 2 pi sqrt(L/g)")
    print("spring period: T = 2 pi sqrt(m/k)")
    print("spring force: F = -k x")

    pause()

menu()
