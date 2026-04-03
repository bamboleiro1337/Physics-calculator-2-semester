# Problem 17.9
# Find the de Broglie wavelength for an alpha particle moving in a circle
# of radius r = 10.0 mm in a magnetic field B = 2.00 mT.

# The Lorentz force provides centripetal force: q*v*B = m*v^2/r  => p = q*B*r
# Alpha particle: charge q = 2e, mass m_alpha ≈ 4*m_p
# lambda = h / p = h / (q * B * r)

h     = 6.626e-34   # J·s
e     = 1.6e-19     # C
r = float(input("Enter r [10.0e-3 m]: ") or "10.0e-3")  # m
B = float(input("Enter B [2.00e-3 T]: ") or "2.00e-3")  # T
q     = 2 * e       # charge of alpha particle

p   = q * B * r
lam = h / p

print("Problem 17.9 – de Broglie wavelength of an alpha particle in a magnetic field")
print(f"  r = {r * 1e3:.1f} mm,  B = {B * 1e3:.2f} mT")
print(f"  q = 2e = {q:.3e} C")
print(f"  Momentum p = q*B*r = {p:.4e} kg·m/s")
print(f"  lambda = h/p = {lam:.4e} m  ({lam * 1e10:.3f} Å)  ({lam * 1e9:.4f} nm)")
