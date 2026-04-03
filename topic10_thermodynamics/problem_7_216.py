# Problem *7.216
# To heat a metal cube (m = 50 g) from 295 K to 400 K, Q = 2050 J of heat is needed.
# Using the Dulong–Petit law, identify the metal.

# Specific heat capacity: c = Q / (m * Delta_T)
# Dulong–Petit: molar heat capacity C_mol = 3*R = 24.94 J/(mol·K)
# Molar mass: M = C_mol / c
# Compare with known elements.

R = 8.314
m = float(input("Enter m [50e-3 kg]: ") or "50e-3")  # kg
T1 = int(float(input("Enter T1 [295 K]: ") or "295"))  # K
T2 = int(float(input("Enter T2 [400 K]: ") or "400"))  # K
Q = int(float(input("Enter Q [2050 J]: ") or "2050"))  # J

delta_T = T2 - T1
c = Q / (m * delta_T)           # J/(kg·K)
C_mol = 3 * R                   # Dulong–Petit molar heat capacity, J/(mol·K)
M = C_mol / c                   # molar mass, kg/mol

# Table of common metals (molar mass in kg/mol)
metals = {
    "Aluminium (Al)": 27e-3,
    "Iron (Fe)":      56e-3,
    "Copper (Cu)":    63.5e-3,
    "Zinc (Zn)":      65.4e-3,
    "Silver (Ag)":    108e-3,
    "Lead (Pb)":      207e-3,
}

print("Problem 7.216 – Identifying a metal via Dulong–Petit law")
print(f"  m = {m * 1e3:.0f} g,  T1 = {T1} K,  T2 = {T2} K,  Q = {Q} J")
print(f"  Specific heat c = Q / (m * DeltaT) = {c:.2f} J/(kg·K)")
print(f"  Dulong–Petit: C_mol = 3R = {C_mol:.2f} J/(mol·K)")
print(f"  Estimated molar mass M = C_mol / c = {M * 1e3:.1f} g/mol")
print()
print("  Closest match:")
for name, M_ref in metals.items():
    diff = abs(M - M_ref) / M_ref * 100
    marker = " <-- best match" if diff < 5 else ""
    print(f"    {name}: M = {M_ref * 1e3:.1f} g/mol  (deviation {diff:.1f}%){marker}")
