"""
FUNGSI LEN()
============
File: len_function.py

len() → fungsi untuk menghitung PANJANG (jumlah item) sesuatu.
Bisa untuk list, tuple, string, dll.
"""

print("=" * 50)
print("FUNGSI LEN()")
print("=" * 50)

# len() pada list
nilai_siswa = [80, 75, 90, 85, 70]
print(f"nilai_siswa = {nilai_siswa}")
print(f"len(nilai_siswa) = {len(nilai_siswa)}  # jumlah item = 5")
print()

# len() pada tuple
tuple_buah = ('Mangga', 'Jeruk', 'Apel')
print(f"tuple_buah = {tuple_buah}")
print(f"len(tuple_buah) = {len(tuple_buah)}  # jumlah item = 3")
print()

# len() pada string
kalimat = "Halo dunia"
print(f"kalimat = '{kalimat}'")
print(f"len(kalimat) = {len(kalimat)}  # jumlah huruf = 10")
print()

# len() pada list kosong
kosong = []
print(f"kosong = {kosong}")
print(f"len(kosong) = {len(kosong)}  # list kosong = 0")
print()

print("💡 len() berguna untuk:")
print("   - Menghitung jumlah siswa dari list nilai")
print("   - Menghitung rata-rata (total / len(data))")
print("   - Mengecek apakah list kosong (len(data) == 0)")