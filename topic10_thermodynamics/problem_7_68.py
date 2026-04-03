# Problem 7.68
# Calculate the internal energy of 14 g of nitrogen at T = 300 K.

# N2 is a diatomic ideal gas with i = 5 degrees of freedom (3 translational + 2 rotational).
# U = (i/2) * nu * R * T,  where nu = m / M

R = 8.314        # J/(mol·K)
m = float(input("Enter m [14e-3 mass, kg]: ") or "14e-3")  # mass, kg
M = float(input("Enter M [28e-3 molar mass of N2, kg/mol]: ") or "28e-3")  # molar mass of N2, kg/mol
T = int(float(input("Enter T [300 temperature, K]: ") or "300"))  # temperature, K
i = int(float(input("Enter i [5 degrees of freedom for diatomic gas]: ") or "5"))  # degrees of freedom for diatomic gas

nu = m / M       # amount of substance, mol
U = (i / 2) * nu * R * T

print("Problem 7.68 – Internal energy of nitrogen")
print(f"  Mass m = {m * 1e3:.0f} g,  Molar mass M = {M * 1e3:.0f} g/mol")
print(f"  nu = m/M = {nu:.3f} mol")
print(f"  Degrees of freedom i = {i}")
print(f"  T = {T} K")
print(f"  U = (i/2) * nu * R * T = {U:.1f} J  ({U / 1e3:.3f} kJ)")
