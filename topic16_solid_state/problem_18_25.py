# Problem 18.25
# Calculate the temperature coefficient of resistance for germanium at T = 300 K.
# Band gap Delta_E = 0.66 eV.

# Resistance R ∝ exp(Delta_E / (2*k_B*T))
# Temperature coefficient: alpha = (1/R) * dR/dT = d(ln R)/dT
#   alpha = -Delta_E / (2*k_B*T^2)
# (negative because resistance decreases with temperature for semiconductors)

k_B = 1.38e-23   # J/K
e_  = 1.6e-19    # C
T = int(float(input("Enter T [300 K]: ") or "300"))  # K
dE  = 0.66 * e_  # J

alpha = -dE / (2 * k_B * T**2)

print("Problem 18.25 – Temperature coefficient of resistance of germanium")
print(f"  T = {T} K,  Delta_E = 0.66 eV")
print(f"  R ∝ exp(Delta_E/(2*k_B*T))")
print(f"  alpha = d(ln R)/dT = -Delta_E/(2*k_B*T^2)")
print(f"  alpha = {alpha:.4f} K^-1  ({alpha:.4e} K^-1)")
print(f"  (Negative: resistance decreases with rising temperature)")
