"""
OPERATOR PENUGASAN
==================
File: penugasan.py

Operator penugasan MENYIMPAN atau MEMPERBARUI nilai variabel.

=   → isi variabel
+=  → tambah lalu simpan (x = x + nilai)
-=  → kurang lalu simpan (x = x - nilai)
*=  → kali lalu simpan (x = x * nilai)
/=  → bagi lalu simpan (x = x / nilai)
//= → floor division lalu simpan
%=  → modulo lalu simpan
**= → pangkat lalu simpan

ANALOGI: Seperti tabungan di celengan.
tabungan += 500 artinya "nabung lagi 500"
"""

# ============================================================
# BAGIAN 1: PENUGASAN DASAR
# ============================================================

print("=" * 50)
print("OPERATOR PENUGASAN")
print("=" * 50)

x = 10
print(f"x = 10         → x = {x}")

x += 5
print(f"x += 5         → x = {x}  (x = x + 5)")

x -= 3
print(f"x -= 3         → x = {x}  (x = x - 3)")

x *= 2
print(f"x *= 2         → x = {x}  (x = x * 2)")

x /= 4
print(f"x /= 4         → x = {x}  (x = x / 4)")

x //= 2
print(f"x //= 2        → x = {x}  (x = x // 2)")

x **= 2
print(f"x **= 2        → x = {x}  (x = x ** 2)")

x %= 5
print(f"x %= 5         → x = {x}  (x = x % 5)")
print()

# ============================================================
# BAGIAN 2: PENUGASAN PRAKTIS
# ============================================================

# Operator penugasan paling sering dipakai di perulangan
# untuk menambah total.

print("=" * 50)
print("PENUGASAN DALAM KONTEKS PRAKTIS")
print("=" * 50)

total = 0
nilai_siswa = [80, 75, 90, 85, 70]

print("Menghitung total nilai dengan +=:")
for nilai in nilai_siswa:
    total += nilai   # sama dengan: total = total + nilai
    print(f"  total += {nilai} → total = {total}")

print(f"\nTotal akhir: {total}")
print()