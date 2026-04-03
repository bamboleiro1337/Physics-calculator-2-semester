# Problem 18.9
# Calculate the molar heat capacity of copper at T = 20 K.
# Debye temperature theta_D = 350 K.

# Debye T^3 law (valid for T << theta_D):
#   C_V = (12*pi^4 / 5) * R * (T / theta_D)^3

import math

R        = 8.314    # J/(mol·K)
theta_D = int(float(input("Enter theta_D [350 K  (Debye temperature of copper)]: ") or "350"))  # K  (Debye temperature of copper)
T = int(float(input("Enter T [20 K]: ") or "20"))  # K

C_V = (12 * math.pi**4 / 5) * R * (T / theta_D)**3

print("Problem 18.9 – Debye heat capacity of copper at T = 20 K")
print(f"  theta_D = {theta_D} K,  T = {T} K")
print(f"  T/theta_D = {T / theta_D:.4f}  (<<1, Debye T^3 law applies)")
print(f"  C_V = (12*pi^4/5)*R*(T/theta_D)^3")
print(f"  C_V = {C_V:.4f} J/(mol·K)")
