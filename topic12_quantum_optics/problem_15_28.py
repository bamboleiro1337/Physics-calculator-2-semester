# Problem 15.28
# A laser pulse lasts tau = 0.13 ms and carries energy E = 10 J.
# The beam is focused on a spot of diameter d = 10 µm on a surface
# perpendicular to the beam with reflectance R = 0.5.
# Find the average radiation pressure.

# Power: P = E / tau
# Intensity: I = P / A,  A = pi*(d/2)^2
# Radiation pressure for partial reflection:
#   p = (1 + R) * I / c

import math

c   = 3e8         # m/s
E = int(float(input("Enter E [10 J]: ") or "10"))  # J
tau = float(input("Enter tau [0.13e-3 s]: ") or "0.13e-3")  # s
d = float(input("Enter d [10e-6 m]: ") or "10e-6")  # m
R   = 0.5         # reflectance

P = E / tau                          # W
A = math.pi * (d / 2) ** 2          # m²
I = P / A                            # W/m²
pressure = (1 + R) * I / c          # Pa

print("Problem 15.28 – Radiation pressure of a laser pulse")
print(f"  Energy E = {E} J,  pulse duration tau = {tau * 1e3:.2f} ms")
print(f"  Spot diameter d = {d * 1e6:.0f} µm  => area A = {A:.4e} m²")
print(f"  Power P = E/tau = {P:.2f} W")
print(f"  Intensity I = P/A = {I:.3e} W/m²")
print(f"  Reflectance R = {R}")
print(f"  Pressure p = (1+R)*I/c = {pressure:.3e} Pa  ({pressure / 1e6:.3f} MPa)")
