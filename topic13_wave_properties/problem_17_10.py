# Problem 17.10
# Electrons accelerated through V = 30.0 V hit a double-slit with
# slit separation d = 50.0 µm. Find the fringe spacing on a screen
# placed L = 100 cm behind the slits.

# de Broglie wavelength: lambda = h / sqrt(2*m_e*e*V)
# Fringe spacing (double-slit): Delta_y = lambda * L / d

import math

h   = 6.626e-34   # J·s
m_e = 9.11e-31    # kg
e   = 1.6e-19     # C
V = float(input("Enter V [30.0 V]: ") or "30.0")  # V
d = float(input("Enter d [50.0e-6 m  (slit separation)]: ") or "50.0e-6")  # m  (slit separation)
L = float(input("Enter L [1.00 m  (screen distance)]: ") or "1.00")  # m  (screen distance)

lam     = h / math.sqrt(2 * m_e * e * V)
delta_y = lam * L / d

print("Problem 17.10 – Electron double-slit diffraction fringe spacing")
print(f"  Accelerating voltage V = {V} V")
print(f"  Slit separation d = {d * 1e6:.1f} µm,  screen distance L = {L} m")
print(f"  de Broglie wavelength lambda = h/sqrt(2*m_e*eV) = {lam:.4e} m")
print(f"  Fringe spacing Delta_y = lambda*L/d = {delta_y:.4e} m  ({delta_y * 1e6:.2f} µm)")
