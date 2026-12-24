"""
MEMAHAMI RANGE()
================
File: range.py

range() itu seperti PENGARIS yang menghasilkan deretan angka.
Ada 3 cara pakai:

1. range(n)        → 0, 1, 2, ..., n-1
2. range(a, b)     → a, a+1, ..., b-1
3. range(a, b, c)  → a, a+c, a+2c, ... (dengan langkah c)

PENTING: Batas akhir TIDAK PERNAH IKUT.
range(5) = [0, 1, 2, 3, 4]  → angka 5 tidak ada!
"""

# ============================================================
# BAGIAN 1: range(n) — mulai dari 0
# ============================================================

print("=" * 50)
print("range(value) — mulai dari 0")
print("=" * 50)

# range(5) = [0, 1, 2, 3, 4]
# Python SELALU mulai dari index 0 kalau tidak ditulis angka awal
for i in range(5):
    print(f"  Ini pengulangan ke-{i}")

print()
print("range(5) = [0, 1, 2, 3, 4]")
print("⚠️  Python selalu mulai dari index 0")
print()

# ============================================================
# BAGIAN 2: range(a, b) — mulai dari a
# ============================================================

print("=" * 50)
print("range(value1, value2) — mulai dari value1")
print("=" * 50)

# range(1, 5) = [1, 2, 3, 4]
# Angka awal = 1, tapi batas akhir (5) TIDAK IKUT
for i in range(1, 5):
    print(f"  Ini pengulangan ke-{i}")

print()
print("range(1, 5) = [1, 2, 3, 4]")
print("⚠️  Angka batas akhir (5) TIDAK ikut")
print()

# ============================================================
# BAGIAN 3: range(1, n + 1) — agar angka terakhir ikut
# ============================================================

# Kalau mau angka 1 sampai 5 TERMASUK 5:
# tulis range(1, 6) → 1, 2, 3, 4, 5
# Atau kalau pakai variabel n: range(1, n + 1)

print("=" * 50)
print("range(1, n + 1) — angka terakhir ikut tampil")
print("=" * 50)

n = 5
print(f"n = {n}")
print(f"range(1, n + 1) = range(1, {n + 1}) = [1, 2, 3, 4, 5]")
print()

for i in range(1, n + 1):
    print(f"  Ini pengulangan ke-{i}")

print()

# ============================================================
# BONUS: range(start, stop, step) — dengan langkah
# ============================================================

print("=" * 50)
print("range(start, stop, step) — dengan langkah")
print("=" * 50)

# Langkah 2: 1, 3, 5, 7, 9 (angka ganjil)
print("for i in range(1, 10, 2):  # ganjil 1..9")
for i in range(1, 10, 2):
    print(f"  {i}")
print()

# Langkah -1: hitung mundur 10 sampai 1
print("for i in range(10, 0, -1):  # hitung mundur")
for i in range(10, 0, -1):
    print(f"  {i}")
print()