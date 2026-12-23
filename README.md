# PHYSIX for the TI-84

Five Python programs for the TI-84 Plus CE Python that solve AP Physics problems and show the steps: the formula, your numbers plugged in, and the answer with units.

```
v = v0 + a t
v0 start m/s:5
v final m/s:20
a accel m/s^2:3
t time s:
1) t=(v-v0)/a
2) t=(20-5)/3
3) t = 5 s
```

## Programs

| File | Covers |
|---|---|
| `KINEMATIX.py` | Kinematics, projectiles, force, energy, momentum, circular motion |
| `MECHGRAV.py` | Momentum and impulse, collisions, circular motion, gravitation, torque |
| `ROTATION.py` | Angular kinematics, rotational energy, angular momentum, inertia, rolling |
| `FLUIDS.py` | Pressure, buoyancy, continuity, Bernoulli, wave speed |
| `HARMONIX.py` | Springs, pendulums, simple harmonic motion, standing waves |

## Putting them on a calculator

1. Download the files in `programs/`.
2. Open TI Connect CE, plug in the calculator, and send the files.
3. Calculator program names can only be 8 characters, so name `KINEMATIX` something shorter when you send it, like `KINEMATX`.
4. Open the Python App, pick a program, and run it.

Python programs share about 50 KB on the calculator, and all five add up to about 42 KB. If you run out of room, load only the ones you need.

## Using them

- Pick a topic, then a formula. Each prompt says what the letter means and its unit.
- Where it says "Leave the unknown blank", press enter on the value you want to find.
- Use SI units: meters, kilograms, seconds. Prompts say when an angle is in degrees or radians.
- g is 9.8 m/s^2.
- If two times both work, it shows both.

## Limits

- You choose the formula. The programs don't work out which one a problem needs.
- Some formulas only go one way, such as pressure, torque and gravitation.
- Kinematics assumes constant acceleration, and projectiles assume no air resistance and landing at launch height.

## Credits

Made by Gabriel Rosa. In December 2026, Claude (AI) helped add the step-by-step display and prompt definitions, fix bugs, and write this README.
