# Problem 17.15
# An atom's mean lifetime in an excited state is t = 10^-8 s.
# A photon of wavelength lambda = 600 nm is emitted during the transition.
# Estimate the natural linewidth of the spectral line.

# Energy–time uncertainty: Delta_E * t >= hbar
# Delta_E_min = hbar / t
# Linewidth in frequency: Delta_nu = Delta_E / h = 1 / (2*pi*t)
# Linewidth in wavelength: Delta_lambda = lambda^2 / c * Delta_nu

hbar = 1.0546e-34   # J·s
h    = 6.626e-34    # J·s
c    = 3e8          # m/s
lam = float(input("Enter lam [600e-9 m]: ") or "600e-9")  # m
t = float(input("Enter t [1e-8 s  (mean lifetime)]: ") or "1e-8")  # s  (mean lifetime)

dE   = hbar / t
dnu  = dE / h
dlam = lam**2 / c * dnu

print("Problem 17.15 – Natural linewidth of a spectral line")
print(f"  Mean lifetime t = {t:.0e} s")
print(f"  Wavelength lambda = {lam * 1e9:.0f} nm")
print(f"  Energy uncertainty:      Delta_E   = hbar/t = {dE:.4e} J")
print(f"  Frequency linewidth:     Delta_nu  = {dnu:.4e} Hz  ({dnu:.2e} Hz)")
print(f"  Wavelength linewidth:    Delta_lam = {dlam:.4e} m  ({dlam * 1e12:.4f} pm)")
