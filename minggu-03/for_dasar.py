"""
PERULANGAN FOR DASAR
====================
File: for_dasar.py

Perulangan = menyuruh komputer melakukan sesuatu BERULANG-ULANG.

for = counted loop (perulangan yang TERHITUNG)
Dipakai kalau JUMLAH perulangan sudah diketahui.

Bentuk umum:
    for i in range(banyak_perulangan):
        # kode yang mau diulang
        # harus MENJOROK KE DALAM (indentasi)

PENTING: Python sangat ketat soal indentasi (spasi di depan).
Kode yang mau diulang HARUS diberi spasi/tab di depan.
"""

# ============================================================
# BAGIAN 1: FOR DASAR
# ============================================================

print("=" * 50)
print("PERULANGAN FOR DASAR")
print("=" * 50)

# ulang = 10 → kita simpan angka 10 di variabel
ulang = 10

# for i in range(ulang): → "untuk setiap i dalam rentang 0..9"
# i adalah variabel yang menampung indeks (0, 1, 2, ..., 9)
for i in range(ulang):
    # print(f"...") → f-string, cara menyisipkan variabel ke teks
    # {i} akan diganti dengan nilai i
    print(f"Perulangan ke-{i}")

print()

# ============================================================
# BAGIAN 2: FOR DENGAN INPUT
# ============================================================

# input() → meminta pengguna mengetik sesuatu
# int()   → mengubah teks jadi angka bulat
# Kenapa perlu int()? Karena input() selalu menghasilkan TEKS.
# Kalau mau pakai sebagai angka, harus dikonversi dulu.

print("=" * 50)
print("FOR DENGAN INPUT")
print("=" * 50)

n = int(input("Masukkan jumlah pengulangan: "))
print(f"n: {n}")

# range(1, n + 1) → mulai 1 sampai n (termasuk n)
# Kenapa +1? Karena range() TIDAK menyertakan batas akhir.
# Contoh: n=5 → range(1, 6) → 1, 2, 3, 4, 5
for i in range(1, n + 1):
    print(f"Ini pengulangan ke-{i}")

print()