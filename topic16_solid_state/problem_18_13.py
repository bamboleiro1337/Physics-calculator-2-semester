# Problem 18.13
# Silver: density rho = 10.5e3 kg/m^3, molar mass M = 0.108 kg/mol,
# one conduction electron per atom.
# Find: 1) Fermi energy (maximum electron energy at 0 K),
#        2) average electron energy,
#        3) electron gas pressure.

import math

hbar  = 1.0546e-34   # J·s
m_e   = 9.11e-31     # kg
e_    = 1.6e-19      # C
N_A   = 6.022e23     # mol^-1

rho = float(input("Enter rho [10.5e3 kg/m^3]: ") or "10.5e3")  # kg/m^3
M = float(input("Enter M [0.108 kg/mol]: ") or "0.108")  # kg/mol

# Conduction electron density
n = rho * N_A / M    # m^-3

# Fermi energy: E_F = (hbar^2 / 2m) * (3*pi^2 * n)^(2/3)
E_F = (hbar**2 / (2 * m_e)) * (3 * math.pi**2 * n) ** (2 / 3)

# Average electron energy at 0 K: E_avg = (3/5) * E_F
E_avg = (3 / 5) * E_F

# Electron gas pressure: P = (2/3) * n * E_avg
P = (2 / 3) * n * E_avg

print("Problem 18.13 – Free electron gas in silver")
print(f"  rho = {rho:.2e} kg/m^3,  M = {M * 1e3:.0f} g/mol")
print(f"  Electron density n = rho*N_A/M = {n:.4e} m^-3")
print()
print(f"  1) Fermi energy E_F = {E_F:.4e} J  ({E_F / e_:.2f} eV)")
print(f"  2) Average energy E_avg = (3/5)*E_F = {E_avg:.4e} J  ({E_avg / e_:.2f} eV)")
print(f"  3) Electron gas pressure P = (2/3)*n*E_avg = {P:.4e} Pa  ({P / 1e9:.2f} GPa)")
