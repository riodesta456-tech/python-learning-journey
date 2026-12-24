"""
PERHITUNGAN PADA ARRAY 2D
=========================
File: array_2d_hitung.py

Di array 2D, sum(), mean(), max(), min() punya parameter 'axis':

- axis=0 → menurun (antar BARIS)  → hasil per KOLOM
- axis=1 → ke samping (antar KOLOM) → hasil per BARIS
- tanpa axis → seluruh elemen → satu angka
"""

import numpy as np

nilai = np.array([
    [80, 75, 90],   # Mahasiswa 1
    [70, 85, 65],   # Mahasiswa 2
    [95, 60, 78]    # Mahasiswa 3
])

# ============================================================
# JUMLAH & RATA-RATA TIAP BARIS (axis=1)
# ============================================================

print("=" * 50)
print("TOTAL & RATA-RATA TIAP BARIS (axis=1)")
print("=" * 50)

# axis=1 → per BARIS (per mahasiswa)
total = nilai.sum(axis=1)
rata = nilai.mean(axis=1)

for i in range(len(total)):
    print(f"Mahasiswa {i+1}: total {total[i]}, rata-rata {rata[i]:.2f}")
print()

# ============================================================
# JUMLAH & RATA-RATA TIAP KOLOM (axis=0)
# ============================================================

print("=" * 50)
print("TOTAL & RATA-RATA TIAP KOLOM (axis=0)")
print("=" * 50)

matkul = ["Matematika", "Pemrograman", "Basis Data"]

# axis=0 → per KOLOM (per mata kuliah)
total = nilai.sum(axis=0)
rata = nilai.mean(axis=0)

for j in range(len(matkul)):
    print(f"{matkul[j]:<12}: total {total[j]}, rata-rata {rata[j]:.2f}")
print()

# ============================================================
# SELURUH ELEMEN (TANPA AXIS)
# ============================================================

print("=" * 50)
print("SELURUH ELEMEN (TANPA AXIS)")
print("=" * 50)

print(f"Jumlah seluruh nilai : {nilai.sum()}")
print(f"Nilai tertinggi      : {nilai.max()}")
print(f"Rata-rata seluruhnya : {nilai.mean().round(1)}")