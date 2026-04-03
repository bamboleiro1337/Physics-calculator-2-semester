# Problem *13.18
# Light from a monochromatic source (lambda = 600 nm) falls normally on a circular
# aperture of diameter 6 mm. A screen is placed 3 m behind the aperture.
# 1) How many Fresnel zones fit inside the aperture?
# 2) Will the centre of the diffraction pattern be bright or dark?

# Number of Fresnel zones that fit in radius r:
#   m = r^2 / (lambda * b)
# where b is the distance from aperture to screen.
#
# If m is odd  → the contributions reinforce → centre is BRIGHT.
# If m is even → the contributions partially cancel → centre is DARK.

import math

lam = float(input("Enter lam [600e-9 wavelength, m]: ") or "600e-9")  # wavelength, m
D = float(input("Enter D [6e-3 aperture diameter, m]: ") or "6e-3")  # aperture diameter, m
r = D / 2       # aperture radius, m
b = 3.0         # screen distance, m

m = r**2 / (lam * b)

print("Problem 13.18 – Fresnel diffraction by a circular aperture")
print(f"  Wavelength lambda = {lam * 1e9:.0f} nm")
print(f"  Aperture diameter D = {D * 1e3:.0f} mm  (radius r = {r * 1e3:.1f} mm)")
print(f"  Screen distance b = {b:.0f} m")
print(f"  Number of Fresnel zones: m = r^2 / (lambda * b) = {m:.1f}")
print()
m_int = round(m)
if m_int % 2 == 1:
    centre = "BRIGHT (odd number of zones – amplitudes add up)"
else:
    centre = "DARK (even number of zones – amplitudes partially cancel)"
print(f"  m ≈ {m_int} ({('odd' if m_int % 2 else 'even')}) => centre is {centre}")
