# Problem 14.8
# Find the solar constant (irradiance at Earth's distance from the Sun).
# Assume the Sun radiates as a black body at T = 5800 K.

# Total power radiated by Sun:
#   P = 4 * pi * R_sun^2 * sigma * T^4
# Irradiance at Earth (distance d_SE from Sun):
#   S = P / (4 * pi * d_SE^2) = sigma * T^4 * (R_sun / d_SE)^2

import math

sigma  = 5.67e-8     # W/(m²·K⁴)
T_sun = int(float(input("Enter T_sun [5800 K]: ") or "5800"))  # K
R_sun = float(input("Enter R_sun [6.96e8 m  (solar radius)]: ") or "6.96e8")  # m  (solar radius)
d_SE = float(input("Enter d_SE [1.496e11 m  (Earth–Sun distance, 1 AU)]: ") or "1.496e11")  # m  (Earth–Sun distance, 1 AU)

exitance = sigma * T_sun**4               # W/m² at solar surface
solar_constant = exitance * (R_sun / d_SE) ** 2

print("Problem 14.8 – Solar constant")
print(f"  T_sun = {T_sun} K")
print(f"  R_sun = {R_sun:.3e} m")
print(f"  Earth–Sun distance = {d_SE:.3e} m")
print(f"  Surface exitance M = sigma*T^4 = {exitance:.3e} W/m²")
print(f"  Solar constant S = M*(R_sun/d)^2 = {solar_constant:.1f} W/m²")
