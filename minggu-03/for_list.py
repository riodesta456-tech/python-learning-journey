"""
FOR DENGAN LIST & ENUMERATE()
=============================
File: for_list.py

List = daftar (kumpulan data), ditulis dengan [ ].
Kita bisa mengulang setiap item di dalam list dengan for.

enumerate() = fungsi yang memberi DUA nilai sekaligus:
1. index (nomor urut)
2. item (isinya)

Analogi: seperti daftar hadir.
"Nomor 1, Andi; nomor 2, Budi; ..."
"""

# ============================================================
# BAGIAN 1: FOR DENGAN LIST
# ============================================================

print("=" * 50)
print("FOR DENGAN LIST")
print("=" * 50)

item = ['kopi', 'nasi', 'teh', 'jeruk']

print(f"item = {item}")
print("for isi in item:")
# Cara baca: "Untuk setiap isi di dalam item, cetak isi"
# 'isi' adalah variabel bebas, bisa dinamai apa saja
for isi in item:
    print(f"  {isi}")

print()

# ============================================================
# BAGIAN 2: ENUMERATE() — INDEX + ITEM
# ============================================================

print("=" * 50)
print("ENUMERATE() — INDEX + ITEM")
print("=" * 50)

print("for i, isi in enumerate(item):")
# enumerate() memberikan 2 nilai: i (index) dan isi (item)
for i, isi in enumerate(item):
    print(f"  {i} {isi}")

print()
print("💡 enumerate() mengekstrak:")
print("   1. index (urutan ke berapa)")
print("   2. item (nilai dari list)")
print()

# ============================================================
# BONUS: ENUMERATE() DENGAN START
# ============================================================

# Kalau mau mulai dari 1 (bukan 0), pakai start=1
print("=" * 50)
print("ENUMERATE() DENGAN START")
print("=" * 50)

print("for i, isi in enumerate(item, start=1):")
for i, isi in enumerate(item, start=1):
    print(f"  {i}. {isi}")
print()