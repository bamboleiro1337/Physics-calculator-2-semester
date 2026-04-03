# Problem 17.38
# Write the sets of quantum numbers for electrons in s, p, and d subshells.

# Quantum numbers:
#   n  – principal (1, 2, 3, ...)
#   l  – orbital   (0 to n-1):  l=0 -> s, l=1 -> p, l=2 -> d
#   ml – magnetic  (-l to +l)
#   ms – spin      (-1/2 or +1/2)

subshells = {
    's': 0,
    'p': 1,
    'd': 2,
}

print("Problem 17.38 – Quantum numbers for s, p, d subshells")
print()
for name, l in subshells.items():
    print(f"  {name}-subshell  (l = {l}):")
    for ml in range(-l, l + 1):
        for ms_num in [1, -1]:
            ms = ms_num / 2
            print(f"    l={l}, ml={ml:+d}, ms={ms:+.1f}")
    print(f"    Total states: {2 * (2 * l + 1)}")
    print()
