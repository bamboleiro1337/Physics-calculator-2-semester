# Problem 15.11
# Monochromatic light (lambda = 0.1 µm) hits a metal surface.
# The photoelectric threshold (red boundary) is lambda_red = 0.3 µm.
# What fraction of the photon energy goes into the electron's kinetic energy?

# Einstein's photoelectric equation:
#   E_photon = A + E_kinetic
# where A = h*c/lambda_red  (work function)
#
# Fraction: f = E_kinetic / E_photon = 1 - A / E_photon
#             = 1 - lambda / lambda_red

lam = float(input("Enter lam [0.1e-6 m]: ") or "0.1e-6")  # m
lam_red = float(input("Enter lam_red [0.3e-6 m]: ") or "0.3e-6")  # m

fraction = 1 - lam / lam_red

print("Problem 15.11 – Fraction of photon energy used for kinetic energy")
print(f"  lambda     = {lam * 1e9:.0f} nm")
print(f"  lambda_red = {lam_red * 1e9:.0f} nm")
print(f"  E_photon proportional to 1/lambda")
print(f"  A = h*c/lambda_red,  E_kinetic = h*c*(1/lambda - 1/lambda_red)")
print(f"  Fraction = E_kinetic / E_photon = 1 - lambda/lambda_red")
print(f"  Fraction = {fraction:.4f}  ({fraction * 100:.1f} %)")
