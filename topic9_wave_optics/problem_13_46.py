# Problem 13.46
# Natural light passes through two Nicol prisms whose principal planes make an
# angle of 63°. Each prism absorbs 10 % of the incident light.
# By how much is the natural light attenuated?

# Step 1 – First Nicol: natural light (intensity I0)
#   - Ideal polariser transmits half the intensity.
#   - With 10 % absorption: I1 = I0 * 0.5 * (1 - 0.10)
#
# Step 2 – Second Nicol: linearly polarised light (Malus's law)
#   - I2 = I1 * cos^2(phi) * (1 - 0.10)

import math

phi_deg = float(input("Enter phi_deg [63.0 angle between principal planes, degrees]: ") or "63.0")  # angle between principal planes, degrees
absorption = float(input("Enter absorption [0.10 fractional absorption in each Nicol]: ") or "0.10")  # fractional absorption in each Nicol

phi_rad = math.radians(phi_deg)
cos2 = math.cos(phi_rad) ** 2

I1_over_I0 = 0.5 * (1 - absorption)
I2_over_I1 = cos2 * (1 - absorption)
I2_over_I0 = I1_over_I0 * I2_over_I1

attenuation = 1.0 / I2_over_I0   # how many times weaker

print("Problem 13.46 – Polarisation through two Nicol prisms")
print(f"  Angle between principal planes: phi = {phi_deg:.0f}°")
print(f"  Absorption in each Nicol: {absorption * 100:.0f} %")
print(f"  cos^2(phi) = {cos2:.4f}")
print(f"  After 1st Nicol: I1/I0 = {I1_over_I0:.4f}")
print(f"  After 2nd Nicol: I2/I0 = {I2_over_I0:.5f}")
print(f"  Attenuation factor I0/I2 = {attenuation:.1f}")
