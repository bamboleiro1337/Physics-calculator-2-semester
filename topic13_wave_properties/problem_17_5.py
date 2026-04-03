# Problem 17.5
# Find the de Broglie wavelength for protons with energy 1.00 eV and 1.00 keV.

# Non-relativistic:  lambda = h / sqrt(2 * m_p * E)

import math

h   = 6.626e-34   # J·s
m_p = float(input("Enter m_p [1.67e-27 kg]: ") or "1.67e-27")  # kg
e   = 1.6e-19     # C

energies = [
    ("1.00 eV",  1.00 * e),
    ("1.00 keV", 1.00e3 * e),
]

print("Problem 17.5 – de Broglie wavelength for protons")
print(f"  lambda = h / sqrt(2 * m_p * E)")
print()
for label, E in energies:
    lam = h / math.sqrt(2 * m_p * E)
    print(f"  E = {label}:  lambda = {lam:.4e} m  ({lam * 1e12:.2f} pm)")
