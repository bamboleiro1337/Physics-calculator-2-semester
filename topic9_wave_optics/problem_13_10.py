# Problem 13.10
# A thin film (n_film = 1.2) is deposited on a glass lens (n_glass = 1.5).
# Find the minimum film thickness for which reflected light is maximally
# suppressed (destructive interference) at wavelength 550 nm.

# Both reflections (air→film and film→glass) occur at boundaries where the
# medium changes from lower to higher refractive index, so both get a π phase
# shift. The net additional phase difference is purely due to the optical path:
#   delta = 2 * n_film * d
# Destructive interference condition:
#   2 * n_film * d = (m + 1/2) * lambda,  m = 0, 1, 2, …
# Minimum thickness → m = 0:
#   d_min = lambda / (4 * n_film)

lambda_nm = float(input("Enter lambda_nm [550e-9 m]: ") or "550e-9")  # m
n_film = float(input("Enter n_film [1.2]: ") or "1.2")
n_glass = float(input("Enter n_glass [1.5]: ") or "1.5")

d_min = lambda_nm / (4 * n_film)

print("Problem 13.10 – Anti-reflection thin film")
print(f"  n_film  = {n_film}")
print(f"  n_glass = {n_glass}")
print(f"  lambda  = {lambda_nm * 1e9:.0f} nm")
print(f"  Both reflections have pi phase shift → condition: 2*n*d = (m+1/2)*lambda")
print(f"  Minimum thickness (m = 0): d = lambda / (4 * n_film)")
print(f"  d_min = {d_min * 1e9:.2f} nm")
