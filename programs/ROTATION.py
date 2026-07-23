import math

def pause():
    input("--- Enter ---")

def num(t):
    while True:
        s = input(t)
        if not s.strip():
            return None
        try:
            return float(s)
        except (ValueError, TypeError):
            print("bad")

def show(label, value, unit):
    if value is not None:
        print(label, "=", round(value, 4), unit)
    else:
        print(label, "= ?")

# ---------- MENU ----------
def menu():
    while True:
        print("")
        print("ROTATION CORE")
        print("1) Angular Kinematics")
        print("2) Rotational Quantities")
        print("0) Quit")

        c = input("> ")

        if c == "1":
            angular()
        elif c == "2":
            rotational()
        elif c == "0":
            break

# ---------- ANGULAR KINEMATICS ----------
def angular():
    while True:
        print("")
        print("ANGULAR KINEMATICS")
        print("1) w = w0 + a t")
        print("2) theta = w0 t + 0.5 a t^2")
        print("3) w^2 = w0^2 + 2 a theta")
        print("0) back")

        c = input("> ")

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

    w0 = num("w0: ")
    w = num("w: ")
    a = num("a: ")
    t = num("t: ")

    if [w0, w, a, t].count(None) != 1:
        print("Need exactly 3 values")
        pause()
        return

    try:
        if w is None:
            show("w", w0 + a * t, "rad/s")
        elif w0 is None:
            show("w0", w - a * t, "rad/s")
        elif a is None:
            show("a", (w - w0) / t, "rad/s^2")
        elif t is None:
            show("t", (w - w0) / a, "s")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

def ang2():
    print("theta = w0 t + 0.5 a t^2")

    theta = num("theta: ")
    w0 = num("w0: ")
    a = num("a: ")
    t = num("t: ")

    if [theta, w0, a, t].count(None) != 1:
        print("Need exactly 3 values")
        pause()
        return

    try:
        if theta is None:
            show("theta", w0 * t + 0.5 * a * t * t, "rad")
        elif w0 is None:
            show("w0", (theta - 0.5 * a * t * t) / t, "rad/s")
        elif a is None:
            show("a", 2 * (theta - w0 * t) / (t * t), "rad/s^2")
        elif t is None:
            if a == 0:
                show("t", theta / w0, "s")
            else:
                disc = w0 * w0 + 2 * a * theta
                if disc < 0:
                    print("no real solution")
                else:
                    sq = math.sqrt(disc)
                    t1 = (-w0 + sq) / a
                    t2 = (-w0 - sq) / a
                    good = [round(k, 4) for k in (t1, t2) if k >= 0]
                    if not good:
                        print("no real solution")
                    else:
                        print("t =", min(good))
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

def ang3():
    print("w^2 = w0^2 + 2 a theta")

    w = num("w: ")
    w0 = num("w0: ")
    a = num("a: ")
    theta = num("theta: ")

    if [w, w0, a, theta].count(None) != 1:
        print("Need exactly 3 values")
        pause()
        return

    try:
        if w is None:
            disc = w0 * w0 + 2 * a * theta
            if disc < 0:
                print("no real solution")
            else:
                show("w", math.sqrt(disc), "rad/s")
        elif w0 is None:
            disc = w * w - 2 * a * theta
            if disc < 0:
                print("no real solution")
            else:
                show("w0", math.sqrt(disc), "rad/s")
        elif a is None:
            show("a", (w * w - w0 * w0) / (2 * theta), "rad/s^2")
        elif theta is None:
            show("theta", (w * w - w0 * w0) / (2 * a), "rad")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

# ---------- ROTATIONAL ----------
def rotational():
    while True:
        print("")
        print("ROTATIONAL QUANTITIES")
        print("1) KE = 0.5 I w^2")
        print("2) L = I w")
        print("3) I = m r^2")
        print("4) v = r w")
        print("0) back")

        c = input("> ")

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
    print("KE = 0.5 I w^2")

    KE = num("KE: ")
    I = num("I: ")
    w = num("w: ")

    try:
        if KE is None and I is not None and w is not None:
            show("KE", 0.5 * I * w * w, "J")
        elif I is None and KE is not None and w is not None:
            show("I", 2 * KE / (w * w), "kg*m^2")
        elif w is None and KE is not None and I is not None:
            val = 2 * KE / I
            if val < 0:
                print("no real solution")
            else:
                show("w", math.sqrt(val), "rad/s")
        else:
            print("Need exactly 2 values")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

def rot_L():
    print("L = I w")

    L = num("L: ")
    I = num("I: ")
    w = num("w: ")

    try:
        if L is None and I is not None and w is not None:
            show("L", I * w, "kg*m^2/s")
        elif I is None and L is not None and w is not None:
            show("I", L / w, "kg*m^2")
        elif w is None and L is not None and I is not None:
            show("w", L / I, "rad/s")
        else:
            print("Need exactly 2 values")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

def rot_I():
    print("I = m r^2")

    I = num("I: ")
    m = num("m: ")
    r = num("r: ")

    try:
        if I is None and m is not None and r is not None:
            show("I", m * r * r, "kg*m^2")
        elif m is None and I is not None and r is not None:
            show("m", I / (r * r), "kg")
        elif r is None and I is not None and m is not None:
            val = I / m
            if val < 0:
                print("no real solution")
            else:
                show("r", math.sqrt(val), "m")
        else:
            print("Need exactly 2 values")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

def rot_v():
    print("v = r w")

    v = num("v: ")
    r = num("r: ")
    w = num("w: ")

    try:
        if v is None and r is not None and w is not None:
            show("v", r * w, "m/s")
        elif r is None and v is not None and w is not None:
            show("r", v / w, "m")
        elif w is None and v is not None and r is not None:
            show("w", v / r, "rad/s")
        else:
            print("Need exactly 2 values")
    except ZeroDivisionError:
        print("undefined (div by 0)")

    pause()

menu()
