"""
FOR ... ELSE
============
File: for_else.py

Kalau for ditambahkan blok else:
blok else HANYA DIJALANKAN kalau perulangan selesai NORMAL
(tidak di-break).

Kegunaan utama: PENCARIAN.
- Kalau item ditemukan → break → else DILEWATI
- Kalau item tidak ditemukan → loop selesai natural → else DIJALANKAN

Analogi: Kamu cari kunci di lemari.
- Kalau ketemu → langsung berhenti ("ketemu!")
- Kalau sudah cek semua laci dan tidak ketemu → "tidak ada"
"""

# ============================================================
# BAGIAN 1: FOR ... ELSE (tanpa break)
# ============================================================

print("=" * 50)
print("FOR ... ELSE (tanpa break)")
print("=" * 50)

listKota = [
    'Jakarta', 'Surabaya', 'Depok', 'Bekasi', 'Solo',
    'Jogjakarta', 'Semarang', 'Makassar'
]

for kota in listKota:
    print(f"  {kota}")
else:
    # Blok ini jalan karena loop selesai natural (tidak ada break)
    print("  Tidak ada lagi item yang tersisa")

print("\n💡 Blok else dieksekusi karena loop selesai natural")
print()

# ============================================================
# BAGIAN 2: FOR ... ELSE + BREAK (PENCARIAN)
# ============================================================

print("=" * 50)
print("FOR ... ELSE + BREAK — PENCARIAN")
print("=" * 50)

# Simulasi pencarian (tanpa input agar bisa dijalankan otomatis)
for kotaYangDicari in ['Solo', 'Bandung']:
    print(f"\nMencari: '{kotaYangDicari}'")

    for i, kota in enumerate(listKota):
        # .lower() → ubah ke huruf kecil semua, biar tidak case-sensitive
        if kota.lower() == kotaYangDicari.lower():
            print(f"  ✅ Kota ditemukan di indeks {i}")
            break   # ketemu → break → else DILEWATI
    else:
        # Blok else hanya jalan kalau TIDAK ada break
        print(f"  ❌ Maaf, '{kotaYangDicari}' tidak ada")

print("\n💡 Jika break dieksekusi → else DILEWATI")
print("💡 Jika loop selesai natural → else DIJALANKAN")
print()

# ============================================================
# BAGIAN 3: VERSI INTERAKTIF (uncomment untuk mencoba)
# ============================================================

# Uncomment baris di bawah untuk mode interaktif:
#
# print("=" * 50)
# print("PENCARIAN KOTA (INTERAKTIF)")
# print("=" * 50)
#
# kotaYangDicari = input('Ketik nama kota yang kamu cari: ')
# print(f'Kota yang anda cari: {kotaYangDicari}')
#
# for i, kota in enumerate(listKota):
#     if kota.lower() == kotaYangDicari.lower():
#         print(f'Kota yang anda cari berada pada indeks {i}')
#         break
# else:
#     print('Maaf, kota yang anda cari tidak ada'))