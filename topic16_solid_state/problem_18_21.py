# Problem *18.21
# Find the shift of the Fermi level in a semiconductor when temperature
# increases by Delta_T = 100 K. The effective hole mass is 10 times the
# effective electron mass (m_h* = 10 * m_e*).

# For a non-degenerate intrinsic semiconductor the Fermi level is:
#   E_F = (E_c + E_v)/2 + (3/4)*k_B*T*ln(m_h*/m_e*)
#
# The temperature-dependent shift:
#   Delta_E_F = (3/4)*k_B*Delta_T*ln(m_h*/m_e*)
#
# With m_h*/m_e* = 10 > 1, the Fermi level shifts UPWARD
# (towards the conduction band).

import math

k_B     = 1.38e-23   # J/K
e_      = 1.6e-19    # C
delta_T = int(float(input("Enter delta_T [100 K]: ") or "100"))  # K
mass_ratio = int(float(input("Enter mass_ratio [10 m_h* / m_e*]: ") or "10"))  # m_h* / m_e*

delta_E_F = (3 / 4) * k_B * delta_T * math.log(mass_ratio)  # J
delta_E_F_eV = delta_E_F / e_

print("Problem *18.21 – Fermi level shift in an intrinsic semiconductor")
print(f"  m_h*/m_e* = {mass_ratio}")
print(f"  Delta_T = {delta_T} K")
print(f"  E_F = E_gap_centre + (3/4)*k_B*T*ln(m_h*/m_e*)")
print(f"  Delta_E_F = (3/4)*k_B*Delta_T*ln(m_h*/m_e*)")
print(f"  Delta_E_F = {delta_E_F:.4e} J  =  {delta_E_F_eV * 1e3:.2f} meV")
print(f"  Direction: upward (towards conduction band), since m_h* > m_e*")
