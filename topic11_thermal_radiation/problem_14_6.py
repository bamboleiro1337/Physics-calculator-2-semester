# Problem 14.6
# A tungsten filament: diameter d = 0.3 mm, length L = 5 cm.
# Supply voltage U = 127 V, current I = 0.31 A.
# The ratio of tungsten's emissivity to that of a black body is epsilon = 0.31.
# Find the filament temperature at thermal equilibrium.

# At equilibrium: P_electric = P_radiation
#   P_electric = U * I
#   P_radiation = epsilon * sigma * A * T^4
# => T = (U*I / (epsilon * sigma * A))^(1/4)

import math

sigma = 5.67e-8   # Stefan–Boltzmann constant, W/(m²·K⁴)
U = int(float(input("Enter U [127 V]: ") or "127"))  # V
I = float(input("Enter I [0.31 A]: ") or "0.31")  # A
d = float(input("Enter d [0.3e-3 m]: ") or "0.3e-3")  # m
L = float(input("Enter L [5e-2 m]: ") or "5e-2")  # m
epsilon = float(input("Enter epsilon [0.31 emissivity ratio (tungsten / black body)]: ") or "0.31")  # emissivity ratio (tungsten / black body)

P_elec = U * I
A = math.pi * d * L          # lateral surface area of the cylinder

T = (P_elec / (epsilon * sigma * A)) ** 0.25

print("Problem 14.6 – Temperature of a tungsten filament")
print(f"  U = {U} V,  I = {I} A  =>  P = {P_elec:.2f} W")
print(f"  Filament: d = {d * 1e3:.1f} mm,  L = {L * 1e2:.0f} cm")
print(f"  Surface area A = pi*d*L = {A:.4e} m²")
print(f"  Emissivity ratio epsilon = {epsilon}")
print(f"  T = (P / (epsilon * sigma * A))^(1/4) = {T:.0f} K")
