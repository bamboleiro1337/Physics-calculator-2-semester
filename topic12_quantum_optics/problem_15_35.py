# Problem 15.35
# Find the energy, mass, and momentum of a photon with wavelength lambda = 380 nm.

h = 6.626e-34   # J·s
c = 3e8         # m/s
e = 1.6e-19     # C (for eV conversion)

lam = float(input("Enter lam [380e-9 m]: ") or "380e-9")  # m

E = h * c / lam           # J
m = E / c**2              # kg  (E = mc^2)
p = h / lam               # kg·m/s

print("Problem 15.35 – Energy, mass and momentum of a photon (lambda = 380 nm)")
print(f"  lambda = {lam * 1e9:.0f} nm")
print(f"  Energy:   E = h*c/lambda = {E:.4e} J  ({E / e:.2f} eV)")
print(f"  Mass:     m = E/c^2      = {m:.4e} kg")
print(f"  Momentum: p = h/lambda   = {p:.4e} kg·m/s")
