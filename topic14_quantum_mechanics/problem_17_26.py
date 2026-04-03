# Problem 17.26
# An electron is in a 1-D infinite square well of width L = 0.1 µm.
# The energy change corresponds to a temperature change from T1 = 1 K to T2 = 10 K.
# By how much does the probability of finding the electron at the centre change?

# Energy levels: E_n = n^2 * E1,  E1 = pi^2*hbar^2 / (2*m*L^2)
# The energy is equated to thermal energy: E_n = k_B * T
# Quantum number at temperature T: n = sqrt(k_B * T / E1)
#
# Wave function at centre (x = L/2):
#   psi_n(L/2) = sqrt(2/L) * sin(n*pi/2)
# Probability density at centre:
#   P_n = |psi_n(L/2)|^2 = (2/L) * sin^2(n*pi/2)
#   = 2/L  for odd n,   = 0  for even n.

import math

hbar = 1.0546e-34   # J·s
m_e  = 9.11e-31     # kg
k_B  = 1.38e-23     # J/K
L = float(input("Enter L [0.1e-6 m]: ") or "0.1e-6")  # m

E1 = (math.pi**2 * hbar**2) / (2 * m_e * L**2)

T1 = float(input("Enter T1 [1.0 K]: ") or "1.0")  # K
T2 = float(input("Enter T2 [10.0 K]: ") or "10.0")  # K

n1 = math.sqrt(k_B * T1 / E1)
n2 = math.sqrt(k_B * T2 / E1)

# Round to the nearest integer quantum number
n1_int = round(n1)
n2_int = round(n2)

def prob_at_centre(n, L):
    """Probability density at x=L/2 for quantum number n."""
    return (2 / L) * math.sin(n * math.pi / 2)**2

P1 = prob_at_centre(n1_int, L)
P2 = prob_at_centre(n2_int, L)

print("Problem 17.26 – Probability at centre of square well vs temperature")
print(f"  L = {L * 1e6:.1f} µm")
print(f"  Ground-state energy E1 = {E1:.4e} J")
print()
print(f"  T1 = {T1} K: E = k_B*T1 = {k_B * T1:.3e} J,  n ≈ {n1:.2f}  => n_int = {n1_int}")
print(f"  T2 = {T2} K: E = k_B*T2 = {k_B * T2:.3e} J,  n ≈ {n2:.2f}  => n_int = {n2_int}")
print()
print(f"  P(L/2) for n = {n1_int}: {P1:.4e}  {'(odd -> max)' if n1_int % 2 else '(even -> zero)'}")
print(f"  P(L/2) for n = {n2_int}: {P2:.4e}  {'(odd -> max)' if n2_int % 2 else '(even -> zero)'}")
def is_zero(n):
    return n % 2 == 0  # exact: sin(n*pi/2) = 0 for even n

z1 = is_zero(n1_int)
z2 = is_zero(n2_int)

if not z1 and not z2:
    print(f"  Ratio P2/P1 = {P2 / P1:.2f}")
elif z1 and not z2:
    print("  Probability increased from 0 (even n) to maximum 2/L (odd n).")
    print("  The centre probability increases without limit relative to the initial zero.")
elif not z1 and z2:
    print("  Probability decreased from maximum 2/L (odd n) to 0 (even n).")
else:
    print("  Both states have even n => zero probability at the centre.")
