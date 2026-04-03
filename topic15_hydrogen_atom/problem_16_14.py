# Problem 16.14
# A hydrogen atom emits a photon with wavelength lambda = 486 nm.
# By how much does the kinetic energy of the electron change?

# In the Bohr model the total energy is E_n = -13.6 / n^2  eV.
# By the virial theorem: KE_n = -E_n = +13.6 / n^2  eV.
#
# For the Balmer H_beta line (486 nm): n=4 -> n=2 transition.
# Delta_KE = KE_2 - KE_4

h   = 6.626e-34   # J·s
c   = 3e8         # m/s
e_  = 1.6e-19     # C

lam = float(input("Enter lam [486e-9 m]: ") or "486e-9")  # m

E_photon_J  = h * c / lam
E_photon_eV = E_photon_J / e_

# Identify transition: Balmer series (final state n=2)
# E_photon = 13.6*(1/n_f^2 - 1/n_i^2) with n_f=2
# 486 nm -> n_i = 4
n_f = int(float(input("Enter n_f [2]: ") or "2"))
n_i = int(float(input("Enter n_i [4]: ") or "4"))

KE_i_eV = 13.6 / n_i**2   # eV
KE_f_eV = 13.6 / n_f**2   # eV
dKE_eV  = KE_f_eV - KE_i_eV
dKE_J   = dKE_eV * e_

print("Problem 16.14 – Change in kinetic energy of hydrogen electron")
print(f"  Emitted wavelength lambda = {lam * 1e9:.0f} nm")
print(f"  Photon energy = {E_photon_eV:.3f} eV  (Balmer H_beta, n=4 -> n=2)")
print(f"  KE_n = 13.6/n^2 eV  (virial theorem)")
print(f"  KE(n=4) = {KE_i_eV:.4f} eV")
print(f"  KE(n=2) = {KE_f_eV:.4f} eV")
print(f"  Delta_KE = KE(n=2) - KE(n=4) = {dKE_eV:.4f} eV  = {dKE_J:.4e} J")
print(f"  (Kinetic energy increases as electron moves to lower orbit)")
