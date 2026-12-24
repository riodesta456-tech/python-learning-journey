"""
LOOPING PADA LIST
=================
File: list_looping.py

Looping = menelusuri setiap elemen di dalam list.
Dua cara utama:
1. for item in list      → hanya item
2. for i, item in enumerate(list) → index + item
"""

# ============================================================
# CARA 1: FOR ITEM IN LIST
# ============================================================

print("=" * 50)
print("CARA 1: for item in list")
print("=" * 50)

buah = ['apel', 'mangga', 'pisang']

# Hanya mengambil item
for item in buah:
    print(f"  {item}")
print()

# ============================================================
# CARA 2: ENUMERATE
# ============================================================

print("=" * 50)
print("CARA 2: for i, item in enumerate(list)")
print("=" * 50)

# Mengambil index + item
for i, item in enumerate(buah):
    print(f"  {i} {item}")
print()

# ============================================================
# BONUS: ENUMERATE DENGAN START
# ============================================================

print("=" * 50)
print("BONUS: ENUMERATE DENGAN START")
print("=" * 50)

# Mulai dari 1 (bukan 0)
for i, item in enumerate(buah, start=1):
    print(f"  {i}. {item}")