# Problem 13.3
# Young's double-slit experiment. Slits are illuminated first with wavelength 0.6 µm,
# then with an unknown wavelength. The 7th bright fringe in the first case coincides
# with the 10th dark fringe in the second. Find the unknown wavelength.

# Bright fringe position:  y_m = m * lambda * L / d
# Dark fringe position (k-th dark from centre): y_k = (2k - 1) * lambda * L / (2d)
#
# 7th bright (case 1): y = 7 * lambda1 * L / d
# 10th dark  (case 2): y = (2*10 - 1) * lambda2 * L / (2d) = 19 * lambda2 * L / (2d)
#
# Setting equal: 7 * lambda1 = 19 * lambda2 / 2
# => lambda2 = 14 * lambda1 / 19

lambda1 = float(input("Enter lambda1 [0.6e-6 m]: ") or "0.6e-6")  # m

lambda2 = 14 * lambda1 / 19

print("Problem 13.3 – Young's double-slit experiment")
print(f"  lambda1 = {lambda1 * 1e6:.2f} µm")
print(f"  7th bright fringe (case 1) = 10th dark fringe (case 2)")
print(f"  => lambda2 = 14 * lambda1 / 19")
print(f"  lambda2 = {lambda2 * 1e9:.1f} nm  ({lambda2 * 1e6:.4f} µm)")
