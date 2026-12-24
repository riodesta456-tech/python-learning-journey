"""
OPERATOR PERBANDINGAN
=====================
File: perbandingan.py

Operator perbandingan MEMBANDINGKAN dua nilai.
Hasilnya SELALU True (benar) atau False (salah).

==  sama dengan?
!=  tidak sama dengan?
<   kurang dari?
<=  kurang dari atau sama?
>   lebih besar dari?
>=  lebih besar atau sama?

PENTING:
- =  (satu)  → penugasan (menyimpan nilai)
- == (dua)   → perbandingan (mengecek apakah sama)
"""

# ============================================================
# BAGIAN 1: PERBANDINGAN DASAR
# ============================================================

print("=" * 50)
print("OPERATOR PERBANDINGAN")
print("=" * 50)

a = 10
b = 5

print(f"a = {a}, b = {b}")
print(f"a == b : {a == b}   # False, karena 10 tidak sama dengan 5")
print(f"a != b : {a != b}   # True, karena 10 memang beda dengan 5")
print(f"a < b  : {a < b}    # False, karena 10 tidak kurang dari 5")
print(f"a <= b : {a <= b}   # False, karena 10 tidak kurang atau sama dengan 5")
print(f"a > b  : {a > b}    # True, karena 10 lebih besar dari 5")
print(f"a >= b : {a >= b}   # True, karena 10 lebih besar atau sama dengan 5")
print()

# ============================================================
# BAGIAN 2: PERBANDINGAN TIPE DATA BERBEDA
# ============================================================

# Python agak "sopan" soal tipe data.
# Angka (int) dan teks (str) itu beda tipe.
# 2 == "2" → False, karena 2 (angka) beda dengan "2" (teks)

print("=" * 50)
print("PERBANDINGAN TIPE DATA BERBEDA")
print("=" * 50)

print(f"2 == '2'  : {2 == '2'}   # False, int vs str")
print(f"2 != '2'  : {2 != '2'}   # True, int vs str")
print()

# Kalau pakai <, >, <=, >= antara angka dan teks, Python ERROR (TypeError)
print("Mencoba 5 < '7' (akan error):")
try:
    hasil = 5 < '7'
    print(f"  Hasil: {hasil}")
except TypeError as e:
    print(f"  ❌ TypeError: {e}")
    # TypeError: '<' not supported between instances of 'int' and 'str'
print()

# ============================================================
# BAGIAN 3: MASALAH FLOATING-POINT
# ============================================================

# Angka desimal (float) di komputer kadang TIDAK PERSIS
# seperti yang kita kira. Ini karena komputer menyimpan
# angka dalam bentuk biner.
#
# 0.1 + 0.2 sebenarnya = 0.30000000000000004
# Jadi 0.1 + 0.2 == 0.3 hasilnya False!

print("=" * 50)
print("MASALAH PERBANDINGAN FLOAT")
print("=" * 50)

print("Kasus klasik: 0.1 + 0.2 == 0.3")
print(f"  0.1 + 0.2       = {0.1 + 0.2}")
print(f"  0.1 + 0.2 == 0.3 : {0.1 + 0.2 == 0.3}  # False!")
print()

# SOLUSI: pakai toleransi (epsilon)
# Cek apakah selisihnya sangat kecil (hampir nol)
print("Solusi dengan toleransi:")
toleransi = 1e-9  # 0.000000001
selisih = abs((0.1 + 0.2) - 0.3)
print(f"  |(0.1 + 0.2) - 0.3| = {selisih}")
print(f"  Selisih < {toleransi} : {selisih < toleransi}  # True")
print()
print("💡 Jangan bandingkan float dengan == secara langsung!")