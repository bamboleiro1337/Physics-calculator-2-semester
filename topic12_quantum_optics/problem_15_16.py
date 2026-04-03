# Problem 15.16
# Light ejects electrons that are completely stopped by a retarding potential V0 = 3 V.
# The photoelectric threshold for this metal is nu0 = 6×10^14 s^-1.
# Find the frequency of the light and the work function.

# Einstein: h*nu = A + e*V0
# Work function: A = h*nu0
# => h*nu = h*nu0 + e*V0
# => nu = nu0 + e*V0 / h

h   = 6.626e-34   # J·s
e   = 1.6e-19     # C
nu0 = float(input("Enter nu0 [6e14 Hz  (threshold frequency)]: ") or "6e14")  # Hz  (threshold frequency)
V0 = int(float(input("Enter V0 [3 V   (stopping potential)]: ") or "3"))  # V   (stopping potential)

A   = h * nu0     # work function, J
nu  = nu0 + e * V0 / h

A_eV  = A / e
nu_eV_equiv = h * nu / e   # photon energy in eV

print("Problem 15.16 – Photoelectric effect: frequency and work function")
print(f"  Stopping potential V0 = {V0} V")
print(f"  Threshold frequency nu0 = {nu0:.2e} Hz")
print(f"  Work function A = h*nu0 = {A:.4e} J  ({A_eV:.3f} eV)")
print(f"  Light frequency nu = nu0 + e*V0/h = {nu:.4e} Hz")
print(f"  Photon energy E = h*nu = {h * nu:.4e} J  ({nu_eV_equiv:.2f} eV)")
