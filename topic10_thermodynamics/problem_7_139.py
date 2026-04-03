# Problem *7.139
# Find the heat loss through 1 m² of wall over 24 hours.
# Wall thickness d = 50 cm, outer temperature T_out = 243 K,
# inner temperature T_in = 291 K, thermal conductivity kappa = 0.20 W/(m·K).

# Fourier's law (steady state):
#   Q = kappa * A * (T_in - T_out) / d * t

kappa = float(input("Enter kappa [0.20 W/(m·K)]: ") or "0.20")  # W/(m·K)
A = float(input("Enter A [1.0 m²]: ") or "1.0")  # m²
d = float(input("Enter d [0.50 m]: ") or "0.50")  # m
T_in = int(float(input("Enter T_in [291 K]: ") or "291"))  # K
T_out = int(float(input("Enter T_out [243 K]: ") or "243"))  # K
t = 24 * 3600   # seconds in one day

delta_T = T_in - T_out
Q = kappa * A * delta_T / d * t

print("Problem 7.139 – Heat loss through a wall")
print(f"  Thickness d = {d * 100:.0f} cm")
print(f"  T_in = {T_in} K,  T_out = {T_out} K,  DeltaT = {delta_T} K")
print(f"  kappa = {kappa} W/(m·K),  area A = {A} m²,  time = 24 h")
print(f"  Q = kappa * A * DeltaT / d * t")
print(f"  Q = {Q:.0f} J  ({Q / 1e3:.1f} kJ)  ({Q / 1e6:.3f} MJ)")
