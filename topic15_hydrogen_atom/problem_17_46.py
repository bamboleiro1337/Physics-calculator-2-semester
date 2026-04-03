# Problem *17.46
# Find the ratio of population of energy levels of a laser's active medium
# at T = 27 °C = 300 K, when the emitted wavelength is lambda = 0.6943 µm
# (ruby laser, Cr^3+ R1 line).

# Boltzmann distribution:
#   N2/N1 = exp(-Delta_E / (k_B * T))
# where Delta_E = h * c / lambda

import math

h   = 6.626e-34   # J·s
c   = 3e8         # m/s
k_B = 1.38e-23    # J/K
T = int(float(input("Enter T [300 K  (27 °C)]: ") or "300"))  # K  (27 °C)
lam = float(input("Enter lam [0.6943e-6 m]: ") or "0.6943e-6")  # m

delta_E = h * c / lam    # J
exponent = -delta_E / (k_B * T)
ratio = math.exp(exponent)

print("Problem *17.46 – Boltzmann population ratio for ruby laser levels")
print(f"  lambda = {lam * 1e9:.2f} nm,  T = {T} K")
print(f"  Delta_E = h*c/lambda = {delta_E:.4e} J  ({delta_E / (1.6e-19):.3f} eV)")
print(f"  k_B*T = {k_B * T:.4e} J  ({k_B * T / (1.6e-19) * 1e3:.2f} meV)")
print(f"  Exponent = -Delta_E/(k_B*T) = {exponent:.2f}")
print(f"  N2/N1 = exp(-Delta_E/(k_B*T)) = {ratio:.3e}")
print()
print("  Note: This ratio is essentially zero, confirming that population inversion")
print("  (N2 > N1) cannot be achieved through thermal equilibrium alone.")
