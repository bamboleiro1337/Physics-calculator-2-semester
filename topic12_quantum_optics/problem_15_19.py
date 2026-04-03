# Problem 15.19
# Photoelectric threshold for zinc: lambda_red = 310 nm.
# Zinc is illuminated with lambda = 200 nm.
# Find the maximum kinetic energy of photoelectrons in eV.

# E_kinetic = h*c/lambda - h*c/lambda_red = h*c * (1/lambda - 1/lambda_red)

h = 6.626e-34   # J·s
c = 3e8         # m/s
e = 1.6e-19     # C

lam = float(input("Enter lam [200e-9 m]: ") or "200e-9")  # m
lam_red = float(input("Enter lam_red [310e-9 m]: ") or "310e-9")  # m

E_kin_J  = h * c * (1 / lam - 1 / lam_red)
E_kin_eV = E_kin_J / e

print("Problem 15.19 – Maximum kinetic energy of photoelectrons (zinc)")
print(f"  lambda_red = {lam_red * 1e9:.0f} nm  (work function wavelength)")
print(f"  lambda     = {lam * 1e9:.0f} nm  (incident light)")
print(f"  E_kin = h*c*(1/lambda - 1/lambda_red)")
print(f"  E_kin = {E_kin_J:.4e} J  =  {E_kin_eV:.2f} eV")
