# Problem 14.35
# The Earth radiates as a grey body at T = 280 K.
# Its integral emissive power is 325 kJ/(m²·h).
# Find the emissivity (blackness coefficient).

# Stefan–Boltzmann for a grey body: M_grey = epsilon * sigma * T^4
# => epsilon = M_grey / (sigma * T^4)

sigma = 5.67e-8   # W/(m²·K⁴)
T = int(float(input("Enter T [280 K]: ") or "280"))  # K
M_grey_kJ_per_m2_per_h = int(float(input("Enter M_grey_kJ_per_m2_per_h [325 kJ/(m²·h)]: ") or "325"))  # kJ/(m²·h)

# Convert to W/m²  (1 kJ/h = 1000/3600 W)
M_grey = M_grey_kJ_per_m2_per_h * 1e3 / 3600   # W/m²

epsilon = M_grey / (sigma * T**4)

print("Problem 14.35 – Emissivity (blackness coefficient) of the Earth")
print(f"  T = {T} K")
print(f"  M_grey = {M_grey_kJ_per_m2_per_h} kJ/(m²·h) = {M_grey:.2f} W/m²")
print(f"  sigma*T^4 = {sigma * T**4:.2f} W/m²")
print(f"  epsilon = M_grey / (sigma*T^4) = {epsilon:.3f}")
