"""
SCOPE VARIABEL
==============
File: scope_variabel.py

Scope = ruang lingkup di mana variabel bisa diakses.

- Variabel GLOBAL → di luar fungsi, bisa diakses dari mana saja
- Variabel LOKAL  → di dalam fungsi, hanya bisa diakses di dalam fungsi itu
"""

# ============================================================
# CONTOH 1: LOKAL VS GLOBAL
# ============================================================

print("=" * 50)
print("CONTOH 1: LOKAL VS GLOBAL")
print("=" * 50)

# Variabel global (di luar fungsi)
nama_sekolah = "Universitas ABC"

def info_mahasiswa():
    # Variabel lokal (di dalam fungsi)
    nama = "Budi"
    nim = "12345"
    # Bisa akses global & lokal di sini
    print(f"{nama} ({nim}) kuliah di {nama_sekolah}")

# Panggil fungsi
info_mahasiswa()

# Mencoba akses variabel lokal di luar fungsi → ERROR!
# print(nama)  # NameError: name 'nama' is not defined
print()

# ============================================================
# CONTOH 2: MENGUBAH VARIABEL GLOBAL
# ============================================================

print("=" * 50)
print("CONTOH 2: MENGUBAH VARIABEL GLOBAL")
print("=" * 50)

# Variabel global
counter = 0

def tambah_counter():
    # keyword 'global' → izin mengubah variabel global
    global counter
    counter += 1
    print(f"Counter: {counter}")

# Panggil 2 kali
tambah_counter()
tambah_counter()
print()

# ============================================================
# BONUS: KALAU LUPA 'global' → ERROR
# ============================================================

print("=" * 50)
print("BONUS: KALAU LUPA 'global'")
print("=" * 50)

def salah():
    # Tanpa 'global', ini akan bikin variabel LOKAL baru,
    # bukan mengubah variabel global
    counter = 100
    print(f"counter lokal: {counter}")

salah()
print(f"counter global masih: {counter}")