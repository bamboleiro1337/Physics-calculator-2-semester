# Problem 13.26
# A diffraction grating has 100 slits per mm (period d = 10 µm). A spectral
# telescope is focused on the 3rd-order maximum. To switch to the symmetric
# 3rd-order maximum on the other side, the tube must be rotated by 20°.
# Find the wavelength of light.

# The grating equation:  d * sin(theta) = m * lambda
# The 3rd-order maxima are at +theta and -theta (symmetric about the normal).
# The telescope rotates from +theta to -theta, sweeping a total angle of 2*theta.
# => 2 * theta = 20°  =>  theta = 10°

import math

slits_per_mm = int(float(input("Enter slits_per_mm [100 slits/mm]: ") or "100"))  # slits/mm
d = 1e-3 / slits_per_mm    # grating period, m  (= 10 µm)
m = int(float(input("Enter m [3 diffraction order]: ") or "3"))  # diffraction order
total_angle_deg = float(input("Enter total_angle_deg [20.0 total rotation angle, degrees]: ") or "20.0")  # total rotation angle, degrees

theta_deg = total_angle_deg / 2   # half the total rotation = diffraction angle
theta_rad = math.radians(theta_deg)

lam = d * math.sin(theta_rad) / m

print("Problem 13.26 – Diffraction grating wavelength")
print(f"  Grating period d = {d * 1e6:.1f} µm")
print(f"  Diffraction order m = {m}")
print(f"  Total rotation angle = {total_angle_deg:.0f}°  => theta = {theta_deg:.0f}°")
print(f"  Grating equation: d * sin(theta) = m * lambda")
print(f"  lambda = d * sin(theta) / m = {lam * 1e9:.1f} nm")
