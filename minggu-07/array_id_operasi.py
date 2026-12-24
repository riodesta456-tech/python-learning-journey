"""
OPERASI PADA ARRAY 1D
=====================
File: array_1d_operasi.py

Array NumPy bisa:
- Diubah elemennya
- Ditambah elemennya (np.append)
- Dihapus elemennya (np.delete)
- Ditelusuri dengan for

CATATAN PENTING:
Array NumPy UKURANNYA TETAP.
np.append() dan np.delete() selalu menghasilkan ARRAY BARU.
Kalau lupa menampung (nilai = ...), isi array tidak berubah.
"""

import numpy as np

# ============================================================
# MENGUBAH NILAI PADA INDEX TERTENTU
# ============================================================

print("=" * 50)
print("MENGUBAH NILAI")
print("=" * 50)

nilai = np.array([80, 75, 90, 65, 85])
print(f"Sebelum: {nilai}")

# Ubah elemen index 3 (nilai 65) jadi 70
nilai[3] = 70
print(f"Setelah: {nilai}")
print()

# ============================================================
# MENAMBAH ELEMEN (np.append)
# ============================================================

print("=" * 50)
print("MENAMBAH ELEMEN")
print("=" * 50)

nilai = np.array([80, 75, 90])
print(f"Sebelum: {nilai}")

# np.append(array, nilai_baru) → hasilnya ARRAY BARU
# HARUS ditampung ke variabel!
nilai = np.append(nilai, [100, 60])
print(f"Setelah: {nilai}")
print()

# ============================================================
# MENGHAPUS ELEMEN (np.delete)
# ============================================================

print("=" * 50)
print("MENGHAPUS ELEMEN")
print("=" * 50)

nilai = np.array([80, 75, 90, 65, 85])
print(f"Sebelum: {nilai}")

# np.delete(array, index) → hapus elemen di index 1
nilai = np.delete(nilai, 1)
print(f"Setelah: {nilai}")
print()

# ============================================================
# MENELUSURI ARRAY 1D
# ============================================================

print("=" * 50)
print("MENELUSURI ARRAY 1D")
print("=" * 50)

nilai = np.array([80, 75, 90, 65, 85])

# Cara 1: langsung isi array
print("Cara 1: for n in nilai")
for n in nilai:
    print(f"  Nilai: {n}")
print()

# Cara 2: dengan index
print("Cara 2: for i in range(len(nilai))")
for i in range(len(nilai)):
    print(f"  Index {i} = {nilai[i]}")