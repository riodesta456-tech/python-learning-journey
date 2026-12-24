"""
OPERATOR LOGIKA
===============
File: logika.py

Operator logika MENGGABUNGKAN beberapa kondisi:

and → True jika KEDUANYA True
or  → True jika SALAH SATU True
not → MEMBALIK nilai (True jadi False, False jadi True)

Contoh sehari-hari:
- Naik roller coaster: tinggi >= 140 AND umur >= 12
- Boleh masuk: punya tiket OR punya undangan
- Tidak lapar: NOT lapar
"""

# ============================================================
# BAGIAN 1: LOGIKA DASAR
# ============================================================

print("=" * 50)
print("OPERATOR LOGIKA DASAR")
print("=" * 50)

umur = 20
punya_ktp = True

print(f"umur = {umur}, punya_ktp = {punya_ktp}")
print(f"umur >= 17 and punya_ktp : {umur >= 17 and punya_ktp}")
# True, karena umur >= 17 (True) DAN punya_ktp (True)

print(f"umur < 17 or punya_ktp   : {umur < 17 or punya_ktp}")
# True, karena umur < 17 (False) TAPI punya_ktp (True) → salah satu True

print(f"not punya_ktp            : {not punya_ktp}")
# False, karena punya_ktp = True, dibalik jadi False
print()

# ============================================================
# BAGIAN 2: TABEL KEBENARAN
# ============================================================

print("=" * 50)
print("TABEL KEBENARAN")
print("=" * 50)

print(f"{'A':<6}{'B':<6}{'A and B':<10}{'A or B':<10}{'not A':<8}")
print("-" * 40)

# Loop untuk semua kombinasi True/False
for a in [True, False]:
    for b in [True, False]:
        print(f"{str(a):<6}{str(b):<6}{str(a and b):<10}"
              f"{str(a or b):<10}{str(not a):<8}")
print()

# ============================================================
# BAGIAN 3: KOMBINASI LOGIKA + PERBANDINGAN
# ============================================================

# Operator logika paling berguna kalau digabung
# dengan operator perbandingan.

print("=" * 50)
print("KOMBINASI LOGIKA + PERBANDINGAN")
print("=" * 50)

nilai = 80
kehadiran = 90

print(f"nilai = {nilai}, kehadiran = {kehadiran}")
print(f"Lulus? (nilai >= 75 and kehadiran >= 80): "
      f"{nilai >= 75 and kehadiran >= 80}")
# True, karena keduanya terpenuhi

print(f"Remedial? (nilai < 75 or kehadiran < 80): "
      f"{nilai < 75 or kehadiran < 80}")
# False, karena tidak ada yang terpenuhi
print()