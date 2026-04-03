# Problem 18.23
# Find by how many times the resistance of an intrinsic semiconductor
# (band gap Delta_E = 0.5 eV) changes when heated from 300 K to 350 K.

# Conductivity of an intrinsic semiconductor:
#   sigma ∝ exp(-Delta_E / (2*k_B*T))
# Resistance R = 1/sigma, so:
#   R(T1) / R(T2) = exp(Delta_E/(2*k_B) * (1/T1 - 1/T2))

import math

k_B     = 1.38e-23   # J/K
e_      = 1.6e-19    # C
T1 = int(float(input("Enter T1 [300 K]: ") or "300"))  # K
T2 = int(float(input("Enter T2 [350 K]: ") or "350"))  # K
dE      = 0.5 * e_   # J

factor = dE / (2 * k_B)
ratio  = math.exp(factor * (1 / T1 - 1 / T2))  # R1/R2  (R decreases with heating)

print("Problem 18.23 – Resistance change of an intrinsic semiconductor")
print(f"  Band gap Delta_E = 0.5 eV")
print(f"  T1 = {T1} K,  T2 = {T2} K")
print(f"  sigma ∝ exp(-Delta_E/(2*k_B*T))")
print(f"  R1/R2 = exp(Delta_E/(2*k_B)*(1/T1 - 1/T2))")
print(f"  R1/R2 = {ratio:.2f}")
print(f"  Resistance decreases {ratio:.2f}-fold upon heating from {T1} K to {T2} K")
