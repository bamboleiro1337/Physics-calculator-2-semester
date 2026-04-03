# Problem 13.22
# A parallel monochromatic beam (lambda = 589 nm) hits a slit of width a = 2 µm
# normally. Find the angles at which diffraction minima are observed.

# Single-slit diffraction minima:
#   a * sin(theta) = m * lambda,  m = ±1, ±2, ±3, …
# Valid while |sin(theta)| ≤ 1.

import math

a = float(input("Enter a [2e-6 slit width, m]: ") or "2e-6")  # slit width, m
lam = float(input("Enter lam [589e-9 wavelength, m]: ") or "589e-9")  # wavelength, m

print("Problem 13.22 – Single-slit diffraction minima")
print(f"  Slit width a = {a * 1e6:.1f} µm")
print(f"  Wavelength lambda = {lam * 1e9:.0f} nm")
print(f"  Condition: a * sin(theta) = m * lambda")
print()
print("  Minima:")

m = 1
while True:
    sin_theta = m * lam / a
    if abs(sin_theta) > 1:
        break
    theta_deg = math.degrees(math.asin(sin_theta))
    print(f"    m = {m:+d}: sin(theta) = {sin_theta:.4f}  => theta = {theta_deg:.1f}°")
    m += 1

print()
print("  (Symmetric minima exist at negative angles as well.)")
