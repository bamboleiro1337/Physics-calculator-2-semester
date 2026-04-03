# Problem *6.104
# In an excited hydrogen atom the electron is in a state with orbital
# quantum number l = 1.  List the possible states in spectroscopic notation
# and find the possible values of the total (inner) quantum number j.

# For l = 1 (p-states), n >= 2.
# Spin quantum number s = 1/2.
# Total angular momentum: j = |l - s| ... (l + s) in integer steps
#   => j = 1/2 or j = 3/2.
# Spectroscopic term: ^{2S+1} L_J  =>  ^2 P_{1/2}  and  ^2 P_{3/2}

print("Problem *6.104 – States of hydrogen with l = 1")
print()
print("  l = 1  (p-subshell),  s = 1/2")
print("  Possible principal quantum numbers: n = 2, 3, 4, ...")
print()
print("  Total angular momentum j = |l ± s|:")
j_values = [abs(1 - 0.5), abs(1 + 0.5)]
for j in sorted(j_values):
    print(f"    j = {j}")
print()
print("  Spectroscopic term notation ^{2S+1}L_J  (S=1/2, 2S+1=2, L=P):")
for j in sorted(j_values):
    print(f"    ^2 P_{{j={j}}}")
print()
print("  States for the lowest few n values:")
for n in range(2, 6):
    for j in sorted(j_values):
        print(f"    n={n}, l=1, j={j}  ->  {n}P_{j}")
