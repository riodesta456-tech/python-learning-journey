"""
LIST DASAR
==========
File: list_dasar.py

List = kumpulan data yang BERURUTAN dan BISA DIUBAH.
Ditulis dengan tanda kurung siku [ ].
Setiap item punya INDEX (nomor posisi) mulai dari 0.
"""

# ============================================================
# MEMBUAT LIST
# ============================================================

print("=" * 50)
print("MEMBUAT LIST")
print("=" * 50)

# List berisi angka
list_angka = [1, 2, 3, 4, 5]
print(f"list_angka = {list_angka}")

# List berisi teks
list_buah = ["Apel", "Jeruk", "Mangga", "Anggur"]
print(f"list_buah  = {list_buah}")

# List campuran
list_campur = [1, "Apel", 3.5, True]
print(f"list_campur = {list_campur}")
print()

# ============================================================
# MENGENAL INDEX
# ============================================================

print("=" * 50)
print("MENGENAL INDEX")
print("=" * 50)

# Posisi index pada list ['apel', 'jeruk', 'pisang']
# Index positif: 0, 1, 2
# Index negatif: -3, -2, -1
print("List: ['apel', 'jeruk', 'pisang']")
print("Index positif:")
print("  ['apel']   → index 0")
print("  ['jeruk']  → index 1")
print("  ['pisang'] → index 2")
print()
print("Index negatif:")
print("  ['apel']   → index -3")
print("  ['jeruk']  → index -2")
print("  ['pisang'] → index -1")
print()

# ============================================================
# MENGAKSES ELEMEN
# ============================================================

print("=" * 50)
print("MENGAKSES ELEMEN")
print("=" * 50)

list1 = ["Apel", "Jeruk", "Mangga", "Anggur"]

# Ambil satu elemen (index 1 = Jeruk)
print(f"list1[1]  = {list1[1]}")

# Ambil elemen terakhir (index -1)
print(f"list1[-1] = {list1[-1]}")

# Ambil beberapa elemen (slice)
# list1[1:3] → index 1 sampai SEBELUM 3 → Jeruk, Mangga
print(f"list1[1:3] = {list1[1:3]}")
print()

# ============================================================
# BONUS: SLICE DENGAN BERBAGAI CARA
# ============================================================

print("=" * 50)
print("BONUS: SLICE")
print("=" * 50)

print(f"list1[:2]  = {list1[:2]}")    # dari awal sampai sebelum index 2
print(f"list1[2:]  = {list1[2:]}")    # dari index 2 sampai akhir
print(f"list1[-2:] = {list1[-2:]}")   # 2 elemen terakhir
print(f"list1[:]   = {list1[:]}")     # copy seluruh list