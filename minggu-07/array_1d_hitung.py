"""
PERHITUNGAN PADA ARRAY 1D
=========================
File: array_1d_hitung.py

Kekuatan NumPy: operasi matematika berlaku ke SEMUA elemen
sekaligus, TANPA perlu perulangan for.
"""

import numpy as np

# ============================================================
# STATISTIK SEDERHANA
# ============================================================

print("=" * 50)
print("STATISTIK SEDERHANA")
print("=" * 50)

nilai = np.array([80, 75, 90, 65, 85])
print(f"nilai = {nilai}")
print()

print(f"Total     : {nilai.sum()}")     # jumlah semua
print(f"Tertinggi : {nilai.max()}")     # nilai terbesar
print(f"Terendah  : {nilai.min()}")     # nilai terkecil
print(f"Rata-rata : {nilai.mean()}")    # rata-rata
print()

# ============================================================
# OPERASI MATEMATIKA PADA SELURUH ELEMEN
# ============================================================

print("=" * 50)
print("OPERASI MATEMATIKA (TANPA FOR)")
print("=" * 50)

print(f"nilai + 5    = {nilai + 5}")      # tambah 5 semua
print(f"nilai * 2    = {nilai * 2}")      # kali 2 semua
print(f"nilai / 100  = {nilai / 100}")    # bagi 100 semua
print()

# ============================================================
# MENYARING DATA DENGAN SYARAT
# ============================================================

print("=" * 50)
print("MENYARING DATA DENGAN SYARAT")
print("=" * 50)

# Perbandingan menghasilkan array True/False
print(f"nilai >= 75       = {nilai >= 75}")
print(f"nilai[nilai >= 75] = {nilai[nilai >= 75]}")
print(f"np.sum(nilai >= 75) = {np.sum(nilai >= 75)}")
# True dihitung sebagai 1 saat dijumlahkan
print()

# ============================================================
# MENCARI POSISI ELEMEN
# ============================================================

print("=" * 50)
print("MENCARI POSISI ELEMEN")
print("=" * 50)

# np.argmax → index nilai terbesar
print(f"np.argmax(nilai) = {np.argmax(nilai)}")

# np.argmin → index nilai terkecil
print(f"np.argmin(nilai) = {np.argmin(nilai)}")

# np.where(cond) → index semua elemen yang cocok
# [0] → ambil array index-nya
print(f"np.where(nilai > 80)[0] = {np.where(nilai > 80)[0]}")