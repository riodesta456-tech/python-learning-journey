"""
PRAKTIKUM 1: FUNGSI DASAR
=========================
File: praktikum_fungsi.py

Soal:
1. Buat fungsi biodata() yang mencetak nama, umur, dan hobi
2. Buat fungsi hitung_persegi_panjang(panjang, lebar) yang
   menghitung dan mengembalikan luas dan keliling
3. Buat fungsi cek_genap_ganjil(angka) yang return
   "Genap" atau "Ganjil"
"""

# ============================================================
# SOAL 1: BIODATA
# ============================================================

def biodata():
    print("Nama : Andi")
    print("Umur : 19 tahun")
    print("Hobi : Coding")

# ============================================================
# SOAL 2: HITUNG PERSEGI PANJANG
# ============================================================

def hitung_persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return luas, keliling

# ============================================================
# SOAL 3: CEK GENAP GANJIL
# ============================================================

def cek_genap_ganjil(angka):
    # Kalau angka dibagi 2 sisanya 0 → genap
    if angka % 2 == 0:
        return "Genap"
    else:
        return "Ganjil"

# ============================================================
# TESTING
# ============================================================

print("=" * 50)
print("PRAKTIKUM 1: FUNGSI DASAR")
print("=" * 50)
print()

print("--- Soal 1: Biodata ---")
biodata()
print()

print("--- Soal 2: Persegi Panjang ---")
luas, keliling = hitung_persegi_panjang(10, 5)
print(f"Luas: {luas}, Keliling: {keliling}")
print()

print("--- Soal 3: Genap / Ganjil ---")
print(f"cek_genap_ganjil(7)  = {cek_genap_ganjil(7)}")
print(f"cek_genap_ganjil(8)  = {cek_genap_ganjil(8)}")
print(f"cek_genap_ganjil(0)  = {cek_genap_ganjil(0)}")