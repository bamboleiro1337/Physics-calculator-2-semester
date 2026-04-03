# Problem 7.81
# During an isothermal process a gas absorbs Q = 314 J of heat.
# Calculate the change in internal energy and the work done by the gas.

# Isothermal process: temperature is constant => internal energy does not change.
# First law of thermodynamics: Q = delta_U + W
# => delta_U = 0,  W = Q

Q = int(float(input("Enter Q [314 heat absorbed, J]: ") or "314"))  # heat absorbed, J

delta_U = int(float(input("Enter delta_U [0 isothermal: temperature constant]: ") or "0"))  # isothermal: temperature constant
W = Q - delta_U     # work done by gas

print("Problem 7.81 – Isothermal process")
print(f"  Heat absorbed Q = {Q} J")
print(f"  Isothermal process: T = const  =>  delta_U = {delta_U} J")
print(f"  First law: W = Q - delta_U = {W} J")
