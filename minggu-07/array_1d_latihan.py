"""
LATIHAN ARRAY 1D DENGAN FUNGSI
==============================
File: array_1d_latihan.py

Tiga latihan yang menggabungkan array NumPy dengan fungsi.
"""

import numpy as np

# ============================================================
# LATIHAN 1: HITUNG RATA-RATA
# ============================================================

print("=" * 50)
print("LATIHAN 1: HITUNG RATA-RATA")
print("=" * 50)

def hitung_rata(data):
    """Menghitung rata-rata array."""
    # Cek dulu apakah array kosong (size = 0)
    # agar tidak terjadi pembagian dengan nol
    if data.size == 0:
        return 0
    return data.mean()

nilai = np.array([80, 75, 90, 65, 85])
print(f"Rata-rata: {hitung_rata(nilai)}")

# Array kosong → return 0 (bukan error)
print(f"Rata-rata array kosong: {hitung_rata(np.array([]))}")
print()

# ============================================================
# LATIHAN 2: HITUNG JUMLAH NILAI LULUS
# ============================================================

print("=" * 50)
print("LATIHAN 2: HITUNG JUMLAH LULUS")
print("=" * 50)

def hitung_lulus(data, batas):
    """Menghitung banyak nilai >= batas."""
    # data >= batas → array True/False
    # np.sum() → jumlahkan True (True = 1)
    return np.sum(data >= batas)

nilai = np.array([80, 55, 90, 65, 85, 40, 70])
lulus = hitung_lulus(nilai, 70)
print(f"Jumlah lulus: {lulus} dari {nilai.size}")
print()

# ============================================================
# LATIHAN 3: NILAI TERTINGGI + INDEX-NYA
# ============================================================

print("=" * 50)
print("LATIHAN 3: NILAI TERTINGGI + INDEX")
print("=" * 50)

def cari_tertinggi(data):
    """Mengembalikan (nilai_tertinggi, index)."""
    posisi = np.argmax(data)
    return data[posisi], posisi

nilai = np.array([80, 75, 90, 65, 85])
angka, index = cari_tertinggi(nilai)
print(f"Nilai tertinggi {angka} ada di index {index}")