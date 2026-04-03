# Problem 17.28
# A particle is in a 1-D infinite square well.
# Find the ratio of the energy gaps between adjacent levels
# for n = 1 and n = 10.

# Energy levels: E_n = n^2 * E1
# Gap between n and n+1:  Delta_E_n = E_{n+1} - E_n = (2n+1) * E1
# Ratio: Delta_E_1 / Delta_E_10 = (2*1+1) / (2*10+1) = 3/21

n1 = int(float(input("Enter n1 [1]: ") or "1"))
n2 = int(float(input("Enter n2 [10]: ") or "10"))

gap1 = 2 * n1 + 1   # in units of E1
gap2 = 2 * n2 + 1

ratio = gap1 / gap2

print("Problem 17.28 – Ratio of energy gaps in an infinite square well")
print(f"  E_n = n^2 * E1")
print(f"  Delta_E_n = E_{{n+1}} - E_n = (2n+1) * E1")
print()
print(f"  Gap at n = {n1}:  Delta_E_{n1}  = {gap1} * E1")
print(f"  Gap at n = {n2}: Delta_E_{n2} = {gap2} * E1")
print(f"  Ratio Delta_E_{n1} / Delta_E_{n2} = {gap1}/{gap2} = {ratio:.4f}")
