# Problem 7.147
# One mole of nitrogen performs a direct Carnot cycle.
# The ratio of maximum to minimum volume V_max/V_min = 10.
# Heater temperature T1 = 580 K, cooler temperature T2 = 290 K.
# Find:  1) heat absorbed per cycle,
#         2) work done per cycle,
#         3) efficiency of the cycle.

# N2 is diatomic: gamma = 7/5,  gamma - 1 = 2/5
# Carnot efficiency: eta = 1 - T2/T1
#
# The Carnot cycle consists of:
#   1→2 isothermal expansion at T1  (absorbs Q1)
#   2→3 adiabatic expansion
#   3→4 isothermal compression at T2
#   4→1 adiabatic compression
#
# For the adiabatic processes: T*V^(gamma-1) = const
#   V3/V2 = (T1/T2)^(1/(gamma-1))  and  V4/V1 = (T1/T2)^(1/(gamma-1))
# => V3/V4 = V2/V1  (isothermal compression ratio = isothermal expansion ratio)
#
# V_max = V3,  V_min = V1
#   V_max/V_min = (V2/V1) * (V3/V2) = x * (T1/T2)^(1/(gamma-1))
# where x = V2/V1 is the expansion ratio during the isothermal at T1.
#
# Q1 = nu * R * T1 * ln(V2/V1) = nu * R * T1 * ln(x)
# W = eta * Q1

import math

R = 8.314
nu = float(input("Enter nu [1.0 1 mol]: ") or "1.0")  # 1 mol
T1 = int(float(input("Enter T1 [580 K  (heater)]: ") or "580"))  # K  (heater)
T2 = int(float(input("Enter T2 [290 K  (cooler)]: ") or "290"))  # K  (cooler)
V_ratio = int(float(input("Enter V_ratio [10 V_max / V_min]: ") or "10"))  # V_max / V_min
gamma = 7 / 5     # diatomic gas

eta = 1 - T2 / T1

# Adiabatic expansion ratio between the two isotherms
adiabatic_ratio = (T1 / T2) ** (1 / (gamma - 1))

# Isothermal expansion ratio at T1
x = V_ratio / adiabatic_ratio

Q1 = nu * R * T1 * math.log(x)
W = eta * Q1

print("Problem 7.147 – Carnot cycle (nitrogen, 1 mol)")
print(f"  T1 = {T1} K,  T2 = {T2} K")
print(f"  V_max/V_min = {V_ratio}")
print(f"  gamma = {gamma}  (diatomic)")
print()
print(f"  Adiabatic volume ratio (T1/T2)^(1/(gamma-1)) = {adiabatic_ratio:.3f}")
print(f"  Isothermal expansion ratio x = V2/V1 = {x:.4f}")
print()
print(f"  1) Q1 = nu*R*T1*ln(x) = {Q1:.1f} J  ({Q1 / 1e3:.3f} kJ)")
print(f"  2) W  = eta * Q1      = {W:.1f} J  ({W / 1e3:.3f} kJ)")
print(f"  3) eta = 1 - T2/T1   = {eta:.2f}  ({eta * 100:.1f} %)")
