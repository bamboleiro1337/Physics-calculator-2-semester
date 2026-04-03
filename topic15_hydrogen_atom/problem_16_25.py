# Problem 16.25
# What quantum number n would correspond to a Bohr orbit of radius r = 1 mm?
# Find the energy of the electron on that orbit.

# Bohr radius: a0 = 0.0529 nm
# Orbit radius: r_n = n^2 * a0  =>  n = sqrt(r / a0)
# Energy: E_n = -13.6 / n^2  eV

import math

a0     = 0.0529e-9   # m  (Bohr radius)
r = float(input("Enter r [1e-3 m  (1 mm)]: ") or "1e-3")  # m  (1 mm)
E_ion = float(input("Enter E_ion [13.6 eV (hydrogen ionisation energy)]: ") or "13.6")  # eV (hydrogen ionisation energy)
e_     = 1.6e-19     # C

n  = math.sqrt(r / a0)
En = -E_ion / n**2   # eV

print("Problem 16.25 – Quantum number for r = 1 mm Bohr orbit")
print(f"  Target radius r = {r * 1e3:.0f} mm")
print(f"  Bohr radius a0 = {a0 * 1e9:.4f} nm")
print(f"  n = sqrt(r/a0) = sqrt({r / a0:.3e}) = {n:.1f}")
print(f"  Energy E_n = -13.6/n^2 = {En:.4e} eV  ({En * e_:.4e} J)")
