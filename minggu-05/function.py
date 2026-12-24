"""
FUNGSI DASAR
============
File: fungsi_dasar.py

Fungsi adalah blok kode yang bisa dipakai BERULANG KALI.
Bayangkan seperti mesin cuci: masukkan baju kotor, tekan tombol,
dapat baju bersih. Kita tidak perlu tahu cara kerjanya.

Sintaks dasar:
    def nama_fungsi():
        # kode yang dijalankan

Fungsi HANYA JALAN kalau DIPANGGIL.
"""

# ============================================================
# CONTOH 1: FUNGSI SALAM
# ============================================================

print("=" * 50)
print("CONTOH 1: FUNGSI SALAM")
print("=" * 50)

# Mendefinisikan fungsi (belum jalan)
def sapa():
    print("Halo! Selamat datang di Python")
    print("Semoga harimu menyenangkan!")

# Memanggil fungsi (baru jalan di sini)
sapa()
print()

# ============================================================
# CONTOH 2: FUNGSI HITUNG LUAS PERSEGI
# ============================================================

print("=" * 50)
print("CONTOH 2: FUNGSI HITUNG LUAS PERSEGI")
print("=" * 50)

def hitung_luas_persegi():
    sisi = 5
    luas = sisi * sisi
    print(f"Luas persegi dengan sisi {sisi} adalah {luas}")

# Panggil fungsi
hitung_luas_persegi()
print()

# ============================================================
# BONUS: MEMANGGIL FUNGSI BERKALI KALI
# ============================================================

print("=" * 50)
print("BONUS: MEMANGGIL FUNGSI BERKALI KALI")
print("=" * 50)

# Karena fungsi bisa dipakai berulang, panggil 3 kali
sapa()
sapa()
sapa()