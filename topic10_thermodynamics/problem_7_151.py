# Problem 7.151
# An ideal gas performs a cycle: 1→2 isochoric, 2→3 adiabatic, 3→1 isothermal.
# Lowest temperature in the cycle T_min = 260 K, highest T_max = 520 K.
# Find the efficiency of the cycle.

# Cycle description:
#   1 → 2  isochoric heating:   T rises from T_min to T_max, V = const, W12 = 0
#   2 → 3  adiabatic expansion: T falls from T_max to T_min (= T1 = T3)
#   3 → 1  isothermal compression at T_min
#
# Heat absorbed: Q_in = Q12 = nu*Cv*(T_max - T_min)   (isochoric)
#
# Work done:
#   W23 = nu*Cv*(T_max - T_min)            (adiabatic – all internal energy → work)
#   W31 = nu*R*T_min*ln(V1/V3)  (isothermal compression, V3 > V1 => W31 < 0)
#
# From the adiabatic 2→3: T_max*V2^(gamma-1) = T_min*V3^(gamma-1)
#   V3/V2 = (T_max/T_min)^(1/(gamma-1))
# Since V1 = V2 (isochoric 1→2):
#   ln(V1/V3) = ln(V2/V3) = -ln(V3/V2) = -(1/(gamma-1))*ln(T_max/T_min)
#
# eta = (W23 + W31) / Q_in
#     = (nu*Cv*(T_max-T_min) - nu*R*T_min*(1/(gamma-1))*ln(T_max/T_min))
#       / (nu*Cv*(T_max-T_min))
#
# Using Cv = R/(gamma-1):
#   eta = 1 - T_min * ln(T_max/T_min) / (T_max - T_min)
# (the result is independent of gamma!)

import math

T_min = int(float(input("Enter T_min [260 K]: ") or "260"))  # K
T_max = int(float(input("Enter T_max [520 K]: ") or "520"))  # K

eta = 1 - T_min * math.log(T_max / T_min) / (T_max - T_min)

print("Problem 7.151 – Efficiency of isochoric–adiabatic–isothermal cycle")
print(f"  T_min = {T_min} K,  T_max = {T_max} K")
print(f"  Cycle: 1→2 isochoric, 2→3 adiabatic, 3→1 isothermal")
print(f"  eta = 1 - T_min * ln(T_max/T_min) / (T_max - T_min)")
print(f"  eta = {eta:.4f}  ({eta * 100:.2f} %)")
