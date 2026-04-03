# Problem 16.6
# How many Balmer series lines of hydrogen fall within the visible spectrum?

# Balmer series: 1/lambda = R_H * (1/2^2 - 1/n^2),  n = 3, 4, 5, ...
# Visible range: approximately 380 nm – 760 nm

R_H = 1.097e7   # m^-1  (Rydberg constant)

# Visible range: 380–760 nm (wide definition used here)
# Some textbooks use 400–700 nm, which gives 4 lines (n=3..6).
lam_min_vis = float(input("Enter lam_min_vis [380e-9 m]: ") or "380e-9")  # m
lam_max_vis = float(input("Enter lam_max_vis [760e-9 m]: ") or "760e-9")  # m

print("Problem 16.6 – Balmer series lines in the visible spectrum")
print(f"  Visible range: {lam_min_vis * 1e9:.0f}–{lam_max_vis * 1e9:.0f} nm")
print()
print("  n     lambda (nm)   visible?")

count = 0
for n in range(3, 20):
    inv_lam = R_H * (1 / 4 - 1 / n**2)
    lam = 1 / inv_lam
    visible = lam_min_vis <= lam <= lam_max_vis
    if visible:
        count += 1
    mark = " <-- visible" if visible else ""
    print(f"  n={n}:  {lam * 1e9:.1f} nm{mark}")
    if lam < lam_min_vis:
        break

print()
print(f"  Number of Balmer lines in visible range: {count}")
