# Problem 17.43
# Using Bohr's quantisation postulate, find the equivalent current corresponding
# to the electron on the first Bohr orbit of hydrogen.

# First Bohr orbit: radius a0, velocity v1
# Period: T1 = 2*pi*a0 / v1
# Current: I = e / T1 = e * v1 / (2*pi*a0)

import math

a0  = 5.29e-11    # m  (Bohr radius)
v1  = 2.19e6      # m/s  (electron speed on first orbit)
e_  = 1.6e-19     # C

T1  = 2 * math.pi * a0 / v1    # period, s
I   = e_ / T1                  # equivalent current, A

print("Problem 17.43 – Equivalent current on first Bohr orbit")
print(f"  a0 = {a0:.3e} m,  v1 = {v1:.3e} m/s")
print(f"  Period T1 = 2*pi*a0/v1 = {T1:.4e} s")
print(f"  Current I = e/T1 = {I:.4e} A  ({I * 1e3:.3f} mA)")
