# Problem *17.16
# The wave function of a particle is psi(r) = A * exp(-r^2 / (2*a^2)).
# Find:
#   1) the normalisation constant A,
#   2) the most probable distance from the force centre.

# Normalisation in 3D spherical coordinates:
#   integral_0^inf |psi(r)|^2 * 4*pi*r^2 dr = 1
#   4*pi*A^2 * integral_0^inf r^2 * exp(-r^2/a^2) dr = 1
#
# Standard Gaussian integral: integral_0^inf r^2 * exp(-r^2/a^2) dr = sqrt(pi)*a^3/4
#
# => 4*pi*A^2 * sqrt(pi)*a^3/4 = 1
# => A^2 = 1 / (pi^(3/2) * a^3)
# => A   = 1 / (pi^(3/4) * a^(3/2))
#
# Most probable distance: maximise radial probability density P(r) = 4*pi*r^2*|psi|^2
#   P(r) proportional to r^2 * exp(-r^2/a^2)
#   dP/dr = 0  =>  2r*exp(-r^2/a^2) - 2*r^3/a^2 * exp(-r^2/a^2) = 0
#   =>  1 - r^2/a^2 = 0  =>  r_mp = a

import math

# Symbolic result (in terms of 'a')
print("Problem *17.16 – Normalisation and most probable distance")
print()
print("  psi(r) = A * exp(-r^2 / (2*a^2))")
print()
print("  1) Normalisation:")
print("     integral 4*pi*r^2*|psi|^2 dr = 1")
print("     4*pi*A^2 * (sqrt(pi)*a^3 / 4) = 1")
print("     A^2 = 1 / (pi^(3/2) * a^3)")
print("     A   = 1 / (pi^(3/4) * a^(3/2))")
print(f"     (Numerically: A = pi^(-3/4) * a^(-3/2),  pi^(3/4) = {math.pi**(3/4):.4f})")
print()
print("  2) Radial probability density P(r) ∝ r^2 * exp(-r^2/a^2)")
print("     dP/dr = 0  =>  r_mp = a")
print("     Most probable distance = a")
