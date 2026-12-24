"""
ARRAY 1D DASAR DENGAN NUMPY
===========================
File: array_1d_dasar.py

Array 1 dimensi (1D) = kumpulan data berurutan dalam satu baris.
Setiap elemen diakses dengan satu index mulai dari 0.

Library: numpy (import numpy as np)
"""

# ============================================================
# MEMBUAT ARRAY 1D
# ============================================================

print("=" * 50)
print("MEMBUAT ARRAY 1D")
print("=" * 50)

import numpy as np

# Membuat array dengan np.array()
nilai = np.array([80, 75, 90, 65, 85])
print(f"nilai = {nilai}")
print(f"tipe  = {type(nilai)}")
# Perhatikan: array NumPy tampil TANPA koma di antara elemen
print()

# ============================================================
# SIFAT-SIFAT ARRAY
# ============================================================

print("=" * 50)
print("SIFAT ARRAY")
print("=" * 50)

print(f"shape = {nilai.shape}")   # bentuk array → (5,)
print(f"ndim  = {nilai.ndim}")    # jumlah dimensi → 1
print(f"size  = {nilai.size}")    # jumlah elemen → 5
print(f"dtype = {nilai.dtype}")   # jenis data → int64
print()

# ============================================================
# POSISI ELEMEN (INDEX)
# ============================================================

print("=" * 50)
print("POSISI ELEMEN (INDEX)")
print("=" * 50)

print("Index  :  0   1   2   3   4")
print("Elemen : 80  75  90  65  85")
print("Negatif: -5  -4  -3  -2  -1")
print()

# ============================================================
# MENGAKSES ELEMEN
# ============================================================

print("=" * 50)
print("MENGAKSES ELEMEN")
print("=" * 50)

# Akses satu elemen berdasarkan index
print(f"nilai[0]  = {nilai[0]}")    # elemen pertama → 80
print(f"nilai[2]  = {nilai[2]}")    # elemen index 2 → 90
print(f"nilai[-1] = {nilai[-1]}")   # elemen terakhir → 85
print()

# ============================================================
# SLICING (AMBIL BEBERAPA ELEMEN)
# ============================================================

print("=" * 50)
print("SLICING")
print("=" * 50)

# array[awal:akhir] → dari awal sampai SEBELUM akhir
print(f"nilai[1:4] = {nilai[1:4]}")   # [75 90 65]
print(f"nilai[:3]  = {nilai[:3]}")    # [80 75 90]
print(f"nilai[::2] = {nilai[::2]}")   # setiap elemen kedua → [80 90 85]
print()

# ============================================================
# INDEX DI LUAR BATAS (ERROR)
# ============================================================

print("=" * 50)
print("INDEX DI LUAR BATAS")
print("=" * 50)

# Array ini hanya punya index 0-4.
# Kalau coba akses index 5 → IndexError
try:
    print(nilai[5])
except IndexError as e:
    print(f"❌ IndexError: {e}")
print()

# ============================================================
# CARA LAIN MEMBUAT ARRAY 1D
# ============================================================

print("=" * 50)
print("CARA LAIN MEMBUAT ARRAY 1D")
print("=" * 50)

# np.zeros(n) → n elemen bernilai 0.0
print(f"np.zeros(4)        = {np.zeros(4)}")

# np.ones(n) → n elemen bernilai 1.0
print(f"np.ones(3)         = {np.ones(3)}")

# np.arange(a, b, step) → deret dari a sampai sebelum b
print(f"np.arange(0, 10, 2) = {np.arange(0, 10, 2)}")

# np.linspace(a, b, n) → n angka rata dari a ke b
print(f"np.linspace(0, 1, 5) = {np.linspace(0, 1, 5)}")