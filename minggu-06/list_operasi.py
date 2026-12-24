"""
OPERASI PADA LIST
=================
File: list_operasi.py

List bisa:
- Ditambah item (append, insert)
- Diubah item-nya
- Dihapus item-nya (remove, pop, del, clear)
- Diurutkan (sort)
"""

# ============================================================
# MENAMBAH ITEM
# ============================================================

print("=" * 50)
print("MENAMBAH ITEM")
print("=" * 50)

# append() → tambah di AKHIR list
list1 = ["Apel", "Jeruk", "Mangga", "Anggur"]
list1.append("Rambutan")
print(f"Setelah append: {list1}")

# append() juga bisa untuk angka
list_angka = [45, 70, 10, 5]
list_angka.append(9)
print(f"Setelah append angka: {list_angka}")

# insert(index, nilai) → sisipkan di posisi tertentu
list_angka = [45, 70, 10, 5]
list_angka.insert(2, 9)   # sisipkan 9 di index 2
print(f"Setelah insert: {list_angka}")
print()

# ============================================================
# MENGUBAH ITEM
# ============================================================

print("=" * 50)
print("MENGUBAH ITEM")
print("=" * 50)

list_angka = [45, 70, 10, 5]
print(f"Sebelum ubah: {list_angka}")
list_angka[0] = 21   # ganti item di index 0
print(f"Setelah ubah: {list_angka}")
print()

# ============================================================
# MENGHAPUS ITEM
# ============================================================

print("=" * 50)
print("MENGHAPUS ITEM")
print("=" * 50)

# remove(nilai) → hapus berdasarkan NILAI
list1 = ["Apel", "Jeruk", "Mangga", "Anggur"]
list1.remove("Jeruk")
print(f"Setelah remove 'Jeruk': {list1}")

# pop(index) → hapus berdasarkan INDEX
list1 = ["Apel", "Jeruk", "Mangga", "Anggur"]
list1.pop(0)   # hapus index 0 (Apel)
print(f"Setelah pop(0): {list1}")

# del list[index] → hapus berdasarkan INDEX juga
list1 = ["Apel", "Jeruk", "Mangga", "Anggur"]
del list1[0]
print(f"Setelah del list[0]: {list1}")

# clear() → hapus SEMUA isi
list1 = ["Apel", "Jeruk", "Mangga", "Anggur"]
list1.clear()
print(f"Setelah clear: {list1}")
print()

# ============================================================
# MENGURUTKAN ITEM
# ============================================================

print("=" * 50)
print("MENGURUTKAN ITEM")
print("=" * 50)

# sort() → urut menaik (A-Z, kecil ke besar)
list1 = ["Apel", "Jeruk", "Mangga", "Anggur"]
list1.sort()
print(f"Setelah sort(): {list1}")

# sort(reverse=True) → urut menurun (Z-A, besar ke kecil)
list1 = ["Apel", "Jeruk", "Mangga", "Anggur"]
list1.sort(reverse=True)
print(f"Setelah sort(reverse=True): {list1}")

# sort() juga bisa untuk angka
list_angka = [45, 70, 10, 5, 9]
list_angka.sort()
print(f"Sort angka: {list_angka}")