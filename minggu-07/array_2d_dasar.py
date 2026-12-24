"""
ARRAY 2D DASAR DENGAN NUMPY
===========================
File: array_2d_dasar.py

Array 2 dimensi (2D) = array yang tersusun dalam BARIS dan KOLOM
seperti tabel atau matriks.

Untuk mengambil satu elemen butuh DUA index:
array[baris, kolom]
"""

import numpy as np

# ============================================================
# MEMBUAT ARRAY 2D
# ============================================================

print("=" * 50)
print("MEMBUAT ARRAY 2D")
print("=" * 50)

# List di dalam list, dibungkus np.array()
# Setiap baris = 1 mahasiswa, setiap kolom = 1 mata kuliah
nilai = np.array([
    [80, 75, 90],
    [70, 85, 65],
    [95, 60, 78]
])

print("nilai =")
print(nilai)
print()

# ============================================================
# SIFAT ARRAY 2D
# ============================================================

print("=" * 50)
print("SIFAT ARRAY 2D")
print("=" * 50)

print(f"shape = {nilai.shape}")   # (3, 3) → 3 baris, 3 kolom
print(f"ndim  = {nilai.ndim}")    # 2 (2 dimensi)
print(f"size  = {nilai.size}")    # 9 (total elemen)
print()

# ============================================================
# MENGAKSES ELEMEN
# ============================================================

print("=" * 50)
print("MENGAKSES ELEMEN")
print("=" * 50)

# array[baris, kolom]
print(f"nilai[0, 0]  = {nilai[0, 0]}")    # baris 0, kolom 0 → 80
print(f"nilai[1, 2]  = {nilai[1, 2]}")    # baris 1, kolom 2 → 65
print(f"nilai[2, 1]  = {nilai[2, 1]}")    # baris 2, kolom 1 → 60
print(f"nilai[-1,-1] = {nilai[-1, -1]}")  # index negatif → 78
print()

# ============================================================
# MENGAMBIL SATU BARIS / SATU KOLOM
# ============================================================

print("=" * 50)
print("AMBIL BARIS / KOLOM")
print("=" * 50)

# Tanda : artinya "semua"

# Ambil seluruh baris 1
print(f"nilai[1]     = {nilai[1]}")

# Ambil seluruh kolom 1 (semua baris, kolom 1)
print(f"nilai[:, 1]  = {nilai[:, 1]}")
print()

# ============================================================
# SLICING (POTONG SEBAGIAN)
# ============================================================

print("=" * 50)
print("SLICING")
print("=" * 50)

# Baris 0 sampai 1, kolom 1 sampai 2
print("nilai[0:2, 1:3] =")
print(nilai[0:2, 1:3])
print()

# ============================================================
# CARA LAIN MEMBUAT ARRAY 2D
# ============================================================

print("=" * 50)
print("CARA LAIN MEMBUAT ARRAY 2D")
print("=" * 50)

# np.zeros((baris, kolom))
print("np.zeros((2, 3)) =")
print(np.zeros((2, 3)))
print()

# np.ones((baris, kolom))
print("np.ones((2, 2)) =")
print(np.ones((2, 2)))
print()

# np.arange().reshape(baris, kolom)
# 1..6 diubah jadi 2x3 (karena 2 x 3 = 6)
print("np.arange(1, 7).reshape(2, 3) =")
print(np.arange(1, 7).reshape(2, 3))