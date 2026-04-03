# Problem 18.2
# Find the molar heat capacity of a solid at T = 3 K in the Einstein model,
# given the characteristic temperature theta_E = 300 K.

# Einstein model:
#   C_V = 3R * (theta_E/T)^2 * exp(theta_E/T) / (exp(theta_E/T) - 1)^2

import math

R        = 8.314    # J/(mol·K)
theta_E = int(float(input("Enter theta_E [300 K]: ") or "300"))  # K
T = int(float(input("Enter T [3 K]: ") or "3"))  # K

x  = theta_E / T    # x >> 1  => in the low-T (quantum) limit
ex = math.exp(x)

C_V = 3 * R * x**2 * ex / (ex - 1)**2

print("Problem 18.2 – Einstein model molar heat capacity at T = 3 K")
print(f"  theta_E = {theta_E} K,  T = {T} K  =>  theta_E/T = {x:.0f}")
print(f"  C_V = 3R*(theta/T)^2 * exp(theta/T)/(exp(theta/T)-1)^2")
print(f"  C_V = {C_V:.4e} J/(mol·K)")
print(f"  (This is essentially zero – quantum freeze-out at T << theta_E)")
