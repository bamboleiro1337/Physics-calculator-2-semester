# Problem *14.22
# The Sun's spectrum peaks at lambda_max = 0.48 µm (like a black body).
# Find:
#   1) the mass the Sun loses per second due to radiation,
#   2) the time for the Sun to lose 1% of its mass.

# Wien's displacement: T = b / lambda_max
# Total power: P = 4*pi*R_sun^2 * sigma * T^4
# Mass–energy equivalence: dm/dt = P / c^2
# Time for 1% mass loss: t = 0.01 * M_sun / (dm/dt)

import math

sigma   = 5.67e-8    # W/(m²·K⁴)
b       = 2.898e-3   # Wien's constant, m·K
c       = 3e8        # m/s
R_sun = float(input("Enter R_sun [6.96e8 m]: ") or "6.96e8")  # m
M_sun = float(input("Enter M_sun [1.989e30 kg]: ") or "1.989e30")  # kg

lam_max = float(input("Enter lam_max [0.48e-6 m]: ") or "0.48e-6")  # m

T_sun = b / lam_max
P_sun = 4 * math.pi * R_sun**2 * sigma * T_sun**4

dm_dt = P_sun / c**2        # kg/s

time_s = 0.01 * M_sun / dm_dt  # seconds for 1% mass loss
time_yr = time_s / (365.25 * 24 * 3600)

print("Problem 14.22 – Mass loss of the Sun due to radiation")
print(f"  lambda_max = {lam_max * 1e6:.2f} µm")
print(f"  T_sun = b / lambda_max = {T_sun:.0f} K")
print(f"  Total radiated power P = {P_sun:.3e} W")
print(f"  dm/dt = P / c^2 = {dm_dt:.3e} kg/s")
print(f"  Time for 1% mass loss = {time_s:.3e} s  (~{time_yr:.2e} years)")
