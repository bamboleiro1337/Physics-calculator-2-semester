# Problem *17.30
# Electrons are accelerated through V = 10 V, then meet a rectangular
# potential barrier of height U0 = 11 eV. Find the barrier width L
# such that 50% of electrons tunnel through.

# Electron energy: E = e * V = 10 eV
# Barrier height:  U0 = 11 eV  =>  U0 - E = 1 eV  (above-barrier regime: kappa is real)
#
# Transmission coefficient through a rectangular barrier (E < U0):
#   T = 1 / [1 + (U0^2 * sinh^2(kappa*L)) / (4*E*(U0-E))]
# where kappa = sqrt(2*m_e*(U0-E)) / hbar
#
# For T = 0.5:
#   U0^2 * sinh^2(kappa*L) / (4*E*(U0-E)) = 1
#   sinh(kappa*L) = 2*sqrt(E*(U0-E)) / U0
#   kappa*L = arcsinh(2*sqrt(E*(U0-E)) / U0)

import math

hbar = 1.0546e-34   # J·s
m_e  = 9.11e-31     # kg
e    = 1.6e-19      # C

V = float(input("Enter V [10.0 V]: ") or "10.0")  # V
U0 = float(input("Enter U0 [11.0 eV]: ") or "11.0")  # eV
E    = V            # eV  (E = eV)

kappa = math.sqrt(2 * m_e * (U0 - E) * e) / hbar

rhs = 2 * math.sqrt(E * (U0 - E)) / U0     # = 2*sqrt(10*1)/11
kL  = math.asinh(rhs)
L   = kL / kappa

print("Problem *17.30 – Barrier width for 50% quantum tunnelling")
print(f"  Electron energy E = {E:.1f} eV")
print(f"  Barrier height U0 = {U0:.1f} eV")
print(f"  U0 - E = {U0 - E:.1f} eV")
print(f"  kappa = sqrt(2*m_e*(U0-E)) / hbar = {kappa:.4e} m^-1")
print()
print(f"  T = 0.5 condition: sinh(kappa*L) = 2*sqrt(E*(U0-E))/U0 = {rhs:.4f}")
print(f"  kappa*L = arcsinh({rhs:.4f}) = {kL:.4f}")
print(f"  L = kappa*L / kappa = {L:.4e} m  ({L * 1e10:.3f} Å)  ({L * 1e9:.4f} nm)")
