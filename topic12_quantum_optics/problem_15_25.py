# Problem *15.25
# X-rays with wavelength lambda0 = 20 pm undergo Compton scattering at 90°.
# Find:
#   1) the change in wavelength,
#   2) the kinetic energy of the recoil electron,
#   3) the momentum of the recoil electron.

import math

h      = 6.626e-34   # J·s
c      = 3e8         # m/s
m_e    = 9.11e-31    # kg
e      = 1.6e-19     # C
lam_C  = h / (m_e * c)   # Compton wavelength ≈ 2.426e-12 m

lam0 = float(input("Enter lam0 [20e-12 m  (incident wavelength)]: ") or "20e-12")  # m  (incident wavelength)
theta = math.pi / 2  # 90° scattering angle

# 1) Change in wavelength (Compton shift)
delta_lam = lam_C * (1 - math.cos(theta))
lam1 = lam0 + delta_lam   # scattered photon wavelength

# 2) Kinetic energy of recoil electron
E_photon0 = h * c / lam0
E_photon1 = h * c / lam1
E_kinetic  = E_photon0 - E_photon1   # energy conservation

# 3) Momentum of recoil electron
# By momentum conservation (theta = 90°, so scattered photon is perpendicular to incident):
#   p_e_x = p0 = h/lam0   (along original direction)
#   p_e_y = -p1 = -h/lam1 (opposite to scattered photon direction)
p0 = h / lam0
p1 = h / lam1
p_e = math.sqrt(p0**2 + p1**2)

print("Problem 15.25 – Compton scattering at 90°")
print(f"  Incident wavelength lambda0 = {lam0 * 1e12:.1f} pm")
print(f"  Scattering angle theta = 90°")
print(f"  Compton wavelength lambda_C = {lam_C * 1e12:.3f} pm")
print()
print(f"  1) Delta lambda = lambda_C*(1-cos90°) = {delta_lam * 1e12:.3f} pm")
print(f"     Scattered wavelength lambda' = {lam1 * 1e12:.3f} pm")
print(f"  2) E_kinetic = {E_kinetic:.4e} J  ({E_kinetic / e:.2f} eV)")
print(f"  3) Recoil electron momentum p_e = {p_e:.4e} kg·m/s")
