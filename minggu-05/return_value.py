"""
FUNGSI DENGAN RETURN VALUE
==========================
File: return_value.py

return = kata kunci untuk "mengembalikan" hasil dari fungsi.
Bedanya dengan print: print hanya MENAMPILKAN, return MENGEMBALIKAN
nilai yang bisa disimpan ke variabel.
"""

# ============================================================
# CONTOH 1: RETURN SEDERHANA
# ============================================================

print("=" * 50)
print("CONTOH 1: RETURN SEDERHANA")
print("=" * 50)

def tambah(a, b):
    hasil = a + b
    return hasil

# Simpan hasil ke variabel
total = tambah(5, 3)
print(f"tambah(5, 3) = {total}")

# Langsung pakai hasilnya
print(f"tambah(10, 20) = {tambah(10, 20)}")
print()

# ============================================================
# CONTOH 2: BEDA PRINT VS RETURN
# ============================================================

print("=" * 50)
print("CONTOH 2: BEDA PRINT VS RETURN")
print("=" * 50)

# Fungsi dengan print (hanya menampilkan)
def fungsi_print(x):
    print(x * 2)

# Fungsi dengan return (mengembalikan nilai)
def fungsi_return(x):
    return x * 2

# Beda hasilnya:
print("Memanggil fungsi_print(5):")
a = fungsi_print(5)   # tampil 10, tapi a = None
print(f"Nilai a = {a}")
print()

print("Memanggil fungsi_return(5):")
b = fungsi_return(5)  # tidak tampil, tapi b = 10
print(f"Nilai b = {b}")
print()

# ============================================================
# CONTOH 3: RETURN MULTIPLE VALUES
# ============================================================

print("=" * 50)
print("CONTOH 3: RETURN MULTIPLE VALUES")
print("=" * 50)

def hitung_lingkaran(jari_jari):
    phi = 3.14
    luas = phi * jari_jari * jari_jari
    keliling = 2 * phi * jari_jari
    # Return 2 nilai sekaligus
    return luas, keliling

# Menerima 2 nilai sekaligus
l, k = hitung_lingkaran(7)
print(f"Luas: {l}, Keliling: {k}")
print()

# Bisa juga langsung unpack
luas, keliling = hitung_lingkaran(10)
print(f"Luas: {luas}, Keliling: {keliling}")