# Problem 14.16
# A black body is heated from T1 = 1000 K to T2 = 3000 K.
# Find:
#   1) by how many times the total emissive power changes,
#   2) by how much the peak wavelength shifts,
#   3) by how many times the maximum spectral exitance changes.

# Stefan–Boltzmann law: M = sigma * T^4
# Wien's displacement:   lambda_max = b / T
# Peak spectral exitance: M_max ∝ T^5  (from Planck's law at the peak)

sigma = 5.67e-8    # W/(m²·K⁴)
b     = 2.898e-3   # Wien's constant, m·K
T1 = int(float(input("Enter T1 [1000 K]: ") or "1000"))  # K
T2 = int(float(input("Enter T2 [3000 K]: ") or "3000"))  # K

# 1) Emissive power ratio
M_ratio = (T2 / T1) ** 4

# 2) Peak wavelength shift
lam1 = b / T1
lam2 = b / T2
delta_lam = lam1 - lam2   # positive: peak moves to shorter wavelength

# 3) Maximum spectral exitance ratio (M_max ∝ T^5)
M_max_ratio = (T2 / T1) ** 5

print("Problem 14.16 – Heating a black body from 1000 K to 3000 K")
print(f"  T1 = {T1} K,  T2 = {T2} K")
print()
print(f"  1) Emissive power ratio M2/M1 = (T2/T1)^4 = {M_ratio:.0f}")
print(f"  2) lambda_max(T1) = {lam1 * 1e6:.2f} µm")
print(f"     lambda_max(T2) = {lam2 * 1e6:.3f} µm")
print(f"     Delta lambda   = {delta_lam * 1e6:.4f} µm  ({delta_lam * 1e9:.1f} nm)")
print(f"  3) M_max ratio (∝ T^5): M_max2/M_max1 = (T2/T1)^5 = {M_max_ratio:.0f}")
