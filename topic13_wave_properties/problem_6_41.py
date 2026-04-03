# Problem 6.41
# Electrons accelerated through V = 2 kV hit a crystal surface (lattice constant
# a = 0.3 nm). Find the number of diffraction maxima in Bragg reflection.

# de Broglie wavelength: lambda = h / sqrt(2*m_e*e*V)
# Bragg condition: 2*a*sin(theta) = m*lambda
# Maximum order: m_max = floor(2*a / lambda)  (because sin(theta) <= 1)

import math

h   = 6.626e-34   # J·s
m_e = 9.11e-31    # kg
e   = 1.6e-19     # C
V = int(float(input("Enter V [2000 V]: ") or "2000"))  # V
a = float(input("Enter a [0.3e-9 m  (lattice constant)]: ") or "0.3e-9")  # m  (lattice constant)

lam = h / math.sqrt(2 * m_e * e * V)

m_max = int(2 * a / lam)   # maximum Bragg order

print("Problem 6.41 – Number of Bragg diffraction maxima")
print(f"  Accelerating voltage V = {V} V")
print(f"  Lattice constant a = {a * 1e9:.1f} nm")
print(f"  de Broglie wavelength lambda = {lam:.4e} m  ({lam * 1e9:.4f} nm)")
print(f"  Bragg condition: 2*a*sin(theta) = m*lambda,  sin(theta) <= 1")
print(f"  Maximum order m_max = floor(2a/lambda) = {m_max}")
print(f"  Number of diffraction maxima = {m_max}")
