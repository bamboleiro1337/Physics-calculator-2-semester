# Problem 7.158
# An ideal refrigerator works on a reverse Carnot cycle.
# External forces do W = 2.10 kJ of work per cycle.
# Temperature of the cold body T_cold = 280 K, heat sink T_hot = 350 K.
# Find:
#   1) heat removed from the cold body per cycle,
#   2) heat delivered to the heat sink per cycle,
#   3) coefficient of performance (COP).

W = float(input("Enter W [2.10e3 work per cycle, J]: ") or "2.10e3")  # work per cycle, J
T_cold = int(float(input("Enter T_cold [280 K]: ") or "280"))  # K
T_hot = int(float(input("Enter T_hot [350 K]: ") or "350"))  # K

# COP (coefficient of performance) for reverse Carnot:
#   COP = Q_cold / W = T_cold / (T_hot - T_cold)
COP = T_cold / (T_hot - T_cold)

Q_cold = COP * W               # heat removed from cold body
Q_hot  = Q_cold + W            # heat delivered to heat sink

print("Problem 7.158 – Reverse Carnot refrigerator")
print(f"  Work per cycle W = {W / 1e3:.2f} kJ")
print(f"  T_cold = {T_cold} K,  T_hot = {T_hot} K")
print()
print(f"  COP = T_cold / (T_hot - T_cold) = {COP:.2f}")
print(f"  1) Q_cold = COP * W = {Q_cold:.1f} J  ({Q_cold / 1e3:.2f} kJ)")
print(f"  2) Q_hot  = Q_cold + W = {Q_hot:.1f} J  ({Q_hot / 1e3:.2f} kJ)")
print(f"  3) COP = {COP:.2f}")
