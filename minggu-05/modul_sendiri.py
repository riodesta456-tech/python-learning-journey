"""
MEMBUAT MODUL SENDIRI
=====================
File: modul_sendiri.py

Kita bisa membuat file .py sendiri dan mengimpornya
seperti modul bawaan Python.

CATATAN:
File modul harus di folder yang sama agar bisa di-import.
Di sini kita simulasikan modul 'kalkulator_sederhana'.
"""

# ============================================================
# MEMBUAT MODUL SENDIRI (SIMULASI)
# ============================================================

# Kalau mau benar-benar bikin modul:
# 1. Buat file baru: kalkulator_sederhana.py
# 2. Isi dengan fungsi-fungsi di bawah ini
# 3. Di file ini, import modulnya: import kalkulator_sederhana

# Simulasi modul (sebenarnya di file terpisah)
# ---- Isi file kalkulator_sederhana.py ----
# def tambah(a, b):
#     return a + b
#
# def kurang(a, b):
#     return a - b
#
# def kali(a, b):
#     return a * b
#
# def bagi(a, b):
#     if b != 0:
#         return a / b
#     else:
#         return "Error: Tidak bisa dibagi nol"
#
# versi = "1.0"
# -------------------------------------------

print("=" * 50)
print("SIMULASI MODUL SENDIRI")
print("=" * 50)
print("(Lihat komentar di file ini untuk cara bikin modul sendiri)")
print()

# Karena modul belum ada file aslinya, kita bikin fungsinya langsung
def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Tidak bisa dibagi nol"

# Variabel dalam modul
versi = "1.0"

# Cara akses: seolah-olah pakai 'kalkulator_sederhana.'
print(f"tambah(5, 3)  = {tambah(5, 3)}")
print(f"kurang(5, 3)  = {kurang(5, 3)}")
print(f"kali(5, 3)    = {kali(5, 3)}")
print(f"bagi(10, 2)   = {bagi(10, 2)}")
print(f"bagi(10, 0)   = {bagi(10, 0)}")
print(f"versi modul   = {versi}")