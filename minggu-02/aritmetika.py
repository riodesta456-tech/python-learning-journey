"""
OPERATOR ARITMETIKA & PRIORITAS OPERASI
========================================
File: aritmetika.py

Operator aritmetika itu seperti kalkulator biasa:
+  tambah
-  kurang
*  kali
/  bagi (selalu hasil desimal/float)
// bagi tapi dibulatkan ke bawah (floor division)
%  sisa hasil bagi (modulo)
** pangkat

Prioritas operasi (dari yang paling kuat):
1. ()        → tanda kurung
2. **        → pangkat
3. * / // %  → kali, bagi, modulo
4. + -       → tambah, kurang
"""

# ============================================================
# BAGIAN 1: OPERATOR DASAR
# ============================================================

print("=" * 50)
print("OPERATOR ARITMETIKA DASAR")
print("=" * 50)

# a dan b adalah operand (angka yang diproses)
a = 8
b = 3

# + adalah operator (simbol untuk operasi)
# a + b adalah ekspresi (kombinasi operand dan operator)
print(f"a = {a}, b = {b}")
print(f"a + b  = {a + b}   # penjumlahan: 8 + 3 = 11")
print(f"a - b  = {a - b}   # pengurangan: 8 - 3 = 5")
print(f"a * b  = {a * b}   # perkalian: 8 * 3 = 24")
print(f"a / b  = {a / b}   # pembagian: hasilnya SELALU float/desimal")
print(f"a // b = {a // b}  # floor division: dibulatkan ke bawah")
print(f"a % b  = {a % b}   # modulo: sisa hasil bagi")
print(f"a ** b = {a ** b}  # pemangkatan: 8 pangkat 3 = 512")
print()

# ============================================================
# BAGIAN 2: BEDA / DAN //
# ============================================================

# Bayangkan 8 permen dibagi ke 3 anak:
# /  → "berapa yang didapat tiap anak?" → 2.666... (boleh desimal)
# // → "berapa permen UTUH yang didapat?" → 2 (dibulatkan ke bawah)
# %  → "berapa sisa permen?" → 2 (karena 8 = 2*3 + 2)

print("=" * 50)
print("BEDA / DAN //")
print("=" * 50)
for x, y in [(10, 3), (10, 4), (10, 5)]:
    print(f"{x} / {y}  = {x / y}  (tipe: {type(x / y).__name__})")
    print(f"{x} // {y} = {x // y}  (tipe: {type(x // y).__name__})")
    print()

# ============================================================
# BAGIAN 3: PRIORITAS OPERASI
# ============================================================

# Python TIDAK menghitung dari kiri ke kanan.
# Dia ikut aturan prioritas seperti matematika di sekolah:
# () > ** > * / // % > + -

print("=" * 50)
print("PRIORITAS OPERASI")
print("=" * 50)

# Tanpa kurung: * dihitung dulu, baru +
# 10 + 5 * 2 = 10 + 10 = 20
hasil1 = 10 + 5 * 2
print(f"10 + 5 * 2 = {hasil1}")
print("  → 5 * 2 = 10 dihitung dulu, lalu 10 + 10 = 20")
print()

# Dengan kurung: () prioritas paling tinggi
# (10 + 5) * 2 = 15 * 2 = 30
hasil2 = (10 + 5) * 2
print(f"(10 + 5) * 2 = {hasil2}")
print("  → 10 + 5 = 15 dihitung dulu, lalu 15 * 2 = 30")
print()

# Contoh lebih rumit:
# a: 2**2=4 → 5*4=20 → 10+20=30
# b: (10+5)=15 → 2**2=4 → 15*4=60
# c: (10+5)=15 → 15*2=30 → 30**2=900
print("Contoh lain:")
print(f"  10 + 5 * 2 ** 2       = {10 + 5 * 2 ** 2}")
print(f"  (10 + 5) * 2 ** 2     = {(10 + 5) * 2 ** 2}")
print(f"  ((10 + 5) * 2) ** 2   = {((10 + 5) * 2) ** 2}")
print()

# TIPS: Kalau ragu, SELALU pakai tanda kurung.
# Komputer tetap benar, tapi kurung membuat kode lebih mudah dibaca.