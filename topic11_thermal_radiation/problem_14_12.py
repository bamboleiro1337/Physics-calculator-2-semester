# Problem 14.12
# A black body radiates P = 10 kW. The wavelength of maximum spectral exitance
# is lambda_max = 700 nm. Find the area of the radiating surface.

# Wien's displacement law:  lambda_max * T = b  (b = 2.898e-3 m·K)
# Stefan–Boltzmann:          P = sigma * A * T^4

import math

sigma = 5.67e-8    # W/(m²·K⁴)
b     = 2.898e-3   # Wien's constant, m·K
P = float(input("Enter P [10e3 W]: ") or "10e3")  # W
lam_max = float(input("Enter lam_max [700e-9 m]: ") or "700e-9")  # m

T = b / lam_max
A = P / (sigma * T**4)

print("Problem 14.12 – Area of a black-body radiator")
print(f"  lambda_max = {lam_max * 1e9:.0f} nm")
print(f"  T = b / lambda_max = {T:.1f} K")
print(f"  P = {P / 1e3:.0f} kW")
print(f"  A = P / (sigma * T^4) = {A:.4e} m²  ({A * 1e4:.2f} cm²)")
