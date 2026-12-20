---
name: physics-helper
description: Calculates basic physics values for oscillations, waves and sound (time period of a spring or pendulum, frequency, wave speed, speed of sound in air) in SI units and shows the steps. Use this skill whenever the user asks for T, f, v or wavelength in simple harmonic motion, pendulum, spring, wave or sound problems, even if they do not mention a script or a calculator.
---

# Physics Helper

Use this skill for basic, first-semester style problems on oscillations, waves and sound.

## Formulas (SI units)

| Quantity | Formula |
|---|---|
| Time period of a mass on a spring | T = 2π√(m / k) |
| Time period of a simple pendulum | T = 2π√(L / g), with g = 9.8 m/s² |
| Frequency | f = 1 / T |
| Wave speed | v = f × λ |
| Speed of sound in air | v = 331 + 0.6 × T (T in °C) |

## Steps

1. Write the given values with their units. Convert everything to SI units first (for example cm to m, g to kg).
2. Pick the matching formula from the table.
3. Substitute the values and calculate.
4. Give the answer with its unit.
5. If the repository's `physics_helper.py` is in the working folder, run it to double-check the answer:
   `python physics_helper.py spring <mass> <k>`, `pendulum <length>`, `frequency <period>`, `wave <frequency> <wavelength>`, `sound <celsius>`.

## Rules

- Keep the explanation short and simple, one step per line.
- If a value is zero or negative where it must be positive, say so instead of calculating.
- If the question needs a formula that is not in the table, say that this skill does not cover it.
