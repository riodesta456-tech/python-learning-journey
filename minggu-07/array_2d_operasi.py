"""
OPERASI PADA ARRAY 2D
=====================
File: array_2d_operasi.py

Array 2D bisa:
- Diubah satu elemennya
- Diubah satu barisnya sekaligus
- Ditambah baris baru (np.vstack)
- Ditelusuri dengan perulangan bersarang
"""

import numpy as np

# ============================================================
# MENGUBAH SATU ELEMEN
# ============================================================

print("=" * 50)
print("MENGUBAH SATU ELEMEN")
print("=" * 50)

nilai = np.array([[80, 75, 90], [70, 85, 65], [95, 60, 78]])
print("Sebelum:")
print(nilai)

# Ubah baris 1, kolom 2 (nilai 65 → 100)
nilai[1, 2] = 100
print("\nSetelah nilai[1, 2] = 100:")
print(nilai)
print()

# ============================================================
# MENGUBAH SATU BARIS SEKALIGUS
# ============================================================

print("=" * 50)
print("MENGUBAH SATU BARIS")
print("=" * 50)

nilai = np.array([[80, 75, 90], [70, 85, 65], [95, 60, 78]])
print("Sebelum:")
print(nilai)

# Ubah seluruh baris 0 jadi [100, 100, 100]
nilai[0] = [100, 100, 100]
print("\nSetelah nilai[0] = [100, 100, 100]:")
print(nilai)
print()

# ============================================================
# MENAMBAH BARIS BARU (np.vstack)
# ============================================================

print("=" * 50)
print("MENAMBAH BARIS BARU")
print("=" * 50)

nilai = np.array([[80, 75, 90], [70, 85, 65]])
print("Sebelum:")
print(nilai)
print(f"shape: {nilai.shape}")
print()

# vstack = vertical stack → susun vertikal (menambah baris)
# Hasilnya ARRAY BARU, harus ditampung!
nilai = np.vstack((nilai, [95, 60, 78]))
print("Setelah np.vstack:")
print(nilai)
print(f"shape: {nilai.shape}")
print()

# ============================================================
# MENELUSURI ARRAY 2D — SEMUA ELEMEN
# ============================================================

print("=" * 50)
print("MENELUSURI SEMUA ELEMEN")
print("=" * 50)

nilai = np.array([[80, 75, 90], [70, 85, 65], [95, 60, 78]])

# Perulangan bersarang: luar = baris, dalam = angka
for baris in nilai:
    for angka in baris:
        # end=" " → supaya tidak ganti baris (spasi)
        print(angka, end=" ")
    print()   # ganti baris setelah tiap baris selesai
print()

# ============================================================
# MENELUSURI DENGAN INDEX BARIS & KOLOM
# ============================================================

print("=" * 50)
print("MENELUSURI DENGAN INDEX")
print("=" * 50)

# shape[0] = jumlah baris (3)
# shape[1] = jumlah kolom (3)
for i in range(nilai.shape[0]):
    for j in range(nilai.shape[1]):
        print(f"nilai[{i}, {j}] = {nilai[i, j]}")