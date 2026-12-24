"""
FOR DENGAN TUPLE
================
File: for_tuple.py

Tuple = mirip list, tapi TIDAK BISA DIUBAH setelah dibuat.
Ditulis dengan ( ).

Tuple juga ITERABLE (bisa diulang) seperti list.
Cara pakai for sama persis.
"""

# ============================================================
# BAGIAN 1: FOR DENGAN TUPLE
# ============================================================

print("=" * 50)
print("FOR DENGAN TUPLE")
print("=" * 50)

# Tuple pakai tanda kurung ( ), bukan [ ]
tupleBuah = ('Mangga', 'Jeruk', 'Apel', 'Pepaya')

print(f"tupleBuah = {tupleBuah}")
print("for buah in tupleBuah:")
for buah in tupleBuah:
    print(f"  {buah}")

print()

# ============================================================
# BONUS: TUPLE UNPACKING
# ============================================================

# Tuple bisa berisi banyak nilai.
# Dalam for, kita bisa "membongkar" tuple sekaligus.

print("=" * 50)
print("TUPLE UNPACKING DALAM FOR")
print("=" * 50)

# List berisi tuple: (nama, nilai)
data = [
    ('Andi', 80),
    ('Budi', 75),
    ('Citra', 90),
]

print("for nama, nilai in data:")
# Setiap tuple dibongkar jadi 2 variabel: nama dan nilai
for nama, nilai in data:
    print(f"  {nama}: {nilai}")
print()