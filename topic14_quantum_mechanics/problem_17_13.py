# Problem 17.13
# Estimate the minimum kinetic energy of an electron localised in a region
# of size Delta_x = 0.10 nm using the Heisenberg uncertainty principle.

# Uncertainty principle:  Delta_x * Delta_p >= hbar
# Minimum momentum uncertainty:  Delta_p = hbar / Delta_x
# Minimum kinetic energy: E_min = (Delta_p)^2 / (2*m_e)

hbar  = 1.0546e-34   # J·s
m_e   = 9.11e-31     # kg
e     = 1.6e-19      # C
dx = float(input("Enter dx [0.10e-9 m]: ") or "0.10e-9")  # m

dp    = hbar / dx
E_min = dp**2 / (2 * m_e)

print("Problem 17.13 – Minimum kinetic energy from Heisenberg uncertainty")
print(f"  Delta_x = {dx * 1e9:.2f} nm")
print(f"  Delta_p_min = hbar / Delta_x = {dp:.4e} kg·m/s")
print(f"  E_min = (Delta_p)^2 / (2*m_e) = {E_min:.4e} J  ({E_min / e:.2f} eV)")
