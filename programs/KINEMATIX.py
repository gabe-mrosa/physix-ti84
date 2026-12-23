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

G = 9.8

def kin1():
    v0 = num("v0 start m/s:")
    v = num("v final m/s:")
    a = num("a accel m/s^2:")
    t = num("t time s:")
    q = {"v0": v0, "v": v, "a": a, "t": t}
    if not one_blank([v0, v, a, t]):
        return
    if v is None:
        solve("v=v0+a*t", q, v0 + a * t, "m/s")
    elif v0 is None:
        solve("v0=v-a*t", q, v - a * t, "m/s")
    elif a is None:
        solve("a=(v-v0)/t", q, (v - v0) / t, "m/s^2")
    else:
        solve("t=(v-v0)/a", q, (v - v0) / a, "s")

def kin2():
    x = num("x displacement m:")
    v0 = num("v0 start m/s:")
    a = num("a accel m/s^2:")
    t = num("t time s:")
    q = {"x": x, "v0": v0, "a": a, "t": t}
    if not one_blank([x, v0, a, t]):
        return
    if x is None:
        solve("x=v0*t+0.5*a*t^2", q, v0 * t + 0.5 * a * t * t, "m")
    elif v0 is None:
        solve("v0=(x-0.5*a*t^2)/t", q, (x - 0.5 * a * t * t) / t, "m/s")
    elif a is None:
        solve("a=2*(x-v0*t)/t^2", q, 2 * (x - v0 * t) / (t * t), "m/s^2")
    else:
        solve_time(("x", "v0"), q)

def kin3():
    v = num("v final m/s:")
    v0 = num("v0 start m/s:")
    a = num("a accel m/s^2:")
    x = num("x displacement m:")
    q = {"v": v, "v0": v0, "a": a, "x": x}
    if not one_blank([v, v0, a, x]):
        return
    if v is None:
        if solve_root("v=sqrt(v0^2+2*a*x)", q, v0 * v0 + 2 * a * x, "m/s"):
            print("(- if moving backward)")
    elif v0 is None:
        if solve_root("v0=sqrt(v^2-2*a*x)", q, v * v - 2 * a * x, "m/s"):
            print("(- if moving backward)")
    elif a is None:
        solve("a=(v^2-v0^2)/(2*x)", q, (v * v - v0 * v0) / (2 * x), "m/s^2")
    else:
        solve("x=(v^2-v0^2)/(2*a)", q, (v * v - v0 * v0) / (2 * a), "m")

def proj():
    print("Lands at launch height")
    v0 = num("v0 launch m/s:")
    th = num("th angle deg:")
    if missing([v0, th]):
        return
    q = {"v0": v0, "th": th, "g": G}
    s = round(math.sin(math.radians(th)), 10)
    s2 = round(math.sin(math.radians(2 * th)), 10)
    print("Time in air")
    solve("t=2*v0*sin(th)/g", q, 2 * v0 * s / G, "s")
    print("Range")
    solve("R=v0^2*sin(2*th)/g", q, v0 * v0 * s2 / G, "m")
    print("Max height")
    solve("h=(v0*sin(th))^2/(2*g)", q, (v0 * s) ** 2 / (2 * G), "m")

def net_force():
    F = num("F net force N:")
    m = num("m mass kg:")
    a = num("a accel m/s^2:")
    q = {"F": F, "m": m, "a": a}
    if not one_blank([F, m, a]):
        return
    if F is None:
        solve("F=m*a", q, m * a, "N")
    elif m is None:
        solve("m=F/a", q, F / a, "kg")
    else:
        solve("a=F/m", q, F / m, "m/s^2")

def weight():
    w = num("W weight N:")
    m = num("m mass kg:")
    q = {"W": w, "m": m, "g": G}
    if not one_blank([w, m]):
        return
    if w is None:
        solve("W=m*g", q, m * G, "N")
    else:
        solve("m=W/g", q, w / G, "kg")

def friction():
    f = num("f friction N:")
    mu = num("mu coefficient:")
    N = num("N normal force N:")
    q = {"f": f, "mu": mu, "N": N}
    if not one_blank([f, mu, N]):
        return
    if f is None:
        solve("f=mu*N", q, mu * N, "N")
    elif mu is None:
        solve("mu=f/N", q, f / N, "")
    else:
        solve("N=f/mu", q, f / mu, "N")

def drop():
    print("From rest: mgh = 1/2 mv^2")
    h = num("h height m:")
    if not missing([h]):
        solve_root("v=sqrt(2*g*h)", {"g": G, "h": h}, 2 * G * h, "m/s")

def kinetic():
    KE = num("KE energy J:")
    m = num("m mass kg:")
    v = num("v speed m/s:")
    q = {"KE": KE, "m": m, "v": v}
    if not one_blank([KE, m, v]):
        return
    if KE is None:
        solve("KE=0.5*m*v^2", q, 0.5 * m * v * v, "J")
    elif m is None:
        solve("m=2*KE/v^2", q, 2 * KE / (v * v), "kg")
    else:
        solve_root("v=sqrt(2*KE/m)", q, 2 * KE / m, "m/s")

def potential():
    PE = num("PE energy J:")
    m = num("m mass kg:")
    h = num("h height m:")
    q = {"PE": PE, "m": m, "h": h, "g": G}
    if not one_blank([PE, m, h]):
        return
    if PE is None:
        solve("PE=m*g*h", q, m * G * h, "J")
    elif m is None:
        solve("m=PE/(g*h)", q, PE / (G * h), "kg")
    else:
        solve("h=PE/(m*g)", q, PE / (m * G), "m")

def work():
    print("th: between F and motion")
    w = num("W work J:")
    F = num("F force N:")
    d = num("d distance m:")
    th = num("th deg (blank=0):") or 0
    q = {"W": w, "F": F, "d": d, "th": th}
    c = round(math.cos(math.radians(th)), 10)
    if not one_blank([w, F, d]):
        return
    if w is None:
        solve("W=F*d*cos(th)", q, F * d * c, "J")
    elif F is None:
        solve("F=W/(d*cos(th))", q, w / (d * c), "N")
    else:
        solve("d=W/(F*cos(th))", q, w / (F * c), "m")

def stick():
    m1 = num("m1 kg:")
    v1 = num("v1 m/s:")
    m2 = num("m2 kg:")
    v2 = num("v2 m/s:")
    vf = num("vf after m/s:")
    q = {"m1": m1, "v1": v1, "m2": m2, "v2": v2, "vf": vf}
    if not one_blank([m1, v1, m2, v2, vf]):
        return
    if vf is None:
        solve("vf=(m1*v1+m2*v2)/(m1+m2)", q,
              (m1 * v1 + m2 * v2) / (m1 + m2), "m/s")
    elif v1 is None:
        solve("v1=((m1+m2)*vf-m2*v2)/m1", q,
              ((m1 + m2) * vf - m2 * v2) / m1, "m/s")
    elif v2 is None:
        solve("v2=((m1+m2)*vf-m1*v1)/m2", q,
              ((m1 + m2) * vf - m1 * v1) / m2, "m/s")
    elif m1 is None:
        solve("m1=m2*(v2-vf)/(vf-v1)", q, m2 * (v2 - vf) / (vf - v1), "kg")
    else:
        solve("m2=m1*(v1-vf)/(vf-v2)", q, m1 * (v1 - vf) / (vf - v2), "kg")

def impulse():
    print("Fill in what you know")
    J = num("J impulse N s:")
    F = num("F avg force N:")
    t = num("t time s:")
    m = num("m mass kg:")
    dv = num("dv change in v m/s:")
    q = {"J": J, "F": F, "t": t, "m": m, "dv": dv}
    if J is None:
        if None not in [F, t]:
            J = F * t
            solve("J=F*t", q, J, "N s")
        elif None not in [m, dv]:
            J = m * dv
            solve("J=m*dv", q, J, "N s")
        else:
            print("Need J, or F and t,")
            print("or m and dv")
            return
        q["J"] = J
    if F is None and t is not None:
        solve("F=J/t", q, J / t, "N")
    if t is None and F is not None:
        solve("t=J/F", q, J / F, "s")
    if m is None and dv is not None:
        solve("m=J/dv", q, J / dv, "kg")
    if dv is None and m is not None:
        solve("dv=J/m", q, J / m, "m/s")

def circ():
    print("a points to the center")
    r = num("r radius m:")
    v = num("v m/s (blank: use T):")
    T = num("T period s:") if v is None else None
    m = num("m kg (blank: skip F):")
    q = {"r": r, "v": v, "T": T, "m": m}
    if missing([r, T if v is None else v]):
        return
    if v is None:
        v = 2 * math.pi * r / T
        solve("v=2*pi*r/T", q, v, "m/s")
        q["v"] = v
    solve("a=v^2/r", q, v * v / r, "m/s^2")
    if m is not None:
        solve("F=m*v^2/r", q, m * v * v / r, "N")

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

print("Study aid: try each step")
print("yourself, then check it")
pick("PHYSIX: KINEMATIX", [
    ("Kinematics", [
        ("v = v0 + a t", kin1),
        ("x = v0 t + 1/2 a t^2", kin2),
        ("v^2 = v0^2 + 2 a x", kin3)]),
    ("Projectile", proj),
    ("Force", [
        ("F = m a", net_force),
        ("W = m g", weight),
        ("f = mu N", friction)]),
    ("Energy", [
        ("v = sqrt(2 g h) (drop)", drop),
        ("KE = 1/2 m v^2", kinetic),
        ("PE = m g h", potential),
        ("W = F d cos(th)", work)]),
    ("Momentum", [
        ("m1 v1+m2 v2=(m1+m2) vf", stick),
        ("J = F t = m dv", impulse)]),
    ("Circular", circ),
    ("Extra Ref", ref)])
