# Problem 7.103
# Argon (m = 400 g) at T1 = 300 K and p1 = 1.00×10^5 Pa is adiabatically
# compressed to p2 = 1.00×10^7 Pa. Find:
#   1) the temperature at the end of compression,
#   2) the ratio of initial to final volume V1/V2,
#   3) the work done by the gas.

# Argon is monatomic: i = 3,  gamma = 5/3 = Cp/Cv
# Adiabatic relations:
#   T2 = T1 * (p2/p1)^((gamma-1)/gamma)
#   V1/V2 = (p2/p1)^(1/gamma)
# Work done by gas (adiabatic):
#   W = -delta_U = -(i/2) * nu * R * (T2 - T1)   [negative for compression]

R = 8.314
m = float(input("Enter m [400e-3 kg]: ") or "400e-3")  # kg
M_Ar = float(input("Enter M_Ar [40e-3 molar mass of Ar, kg/mol]: ") or "40e-3")  # molar mass of Ar, kg/mol
T1 = int(float(input("Enter T1 [300 K]: ") or "300"))  # K
p1 = float(input("Enter p1 [1.00e5 Pa]: ") or "1.00e5")  # Pa
p2 = float(input("Enter p2 [1.00e7 Pa]: ") or "1.00e7")  # Pa
i = int(float(input("Enter i [3 degrees of freedom for monatomic gas]: ") or "3"))  # degrees of freedom for monatomic gas
gamma = (i + 2) / i  # = 5/3

nu = m / M_Ar    # mol

pressure_ratio = p2 / p1

T2 = T1 * pressure_ratio ** ((gamma - 1) / gamma)
V1_over_V2 = pressure_ratio ** (1 / gamma)
W = -(i / 2) * nu * R * (T2 - T1)   # work done by gas

print("Problem 7.103 – Adiabatic compression of argon")
print(f"  m = {m * 1e3:.0f} g,  nu = {nu:.2f} mol")
print(f"  gamma = {gamma:.4f}  (monatomic: i = {i})")
print(f"  T1 = {T1} K,  p1 = {p1:.2e} Pa,  p2 = {p2:.2e} Pa")
print(f"  Pressure ratio p2/p1 = {pressure_ratio:.0e}")
print()
print(f"  1) T2 = T1 * (p2/p1)^((gamma-1)/gamma) = {T2:.1f} K")
print(f"  2) V1/V2 = (p2/p1)^(1/gamma) = {V1_over_V2:.2f}")
print(f"  3) W = -(i/2)*nu*R*(T2-T1) = {W:.1f} J  ({W / 1e3:.2f} kJ)")
print(f"     (negative = work done ON the gas during compression)")
