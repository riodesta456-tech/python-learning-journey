"""
FUNGSI DENGAN PARAMETER
=======================
File: parameter.py

Parameter = nilai yang "dikirim" ke dalam fungsi.
Seperti pesan makanan online: kita kasih tahu alamat (parameter)
agar makanan diantar ke tempat yang benar.
"""

# ============================================================
# CONTOH 1: SATU PARAMETER
# ============================================================

print("=" * 50)
print("CONTOH 1: SATU PARAMETER")
print("=" * 50)

def sapa_nama(nama):
    print(f"Halo {nama}! Apa kabar?")

# Panggil dengan parameter berbeda
sapa_nama("Budi")
sapa_nama("Ani")
print()

# ============================================================
# CONTOH 2: MULTIPLE PARAMETER
# ============================================================

print("=" * 50)
print("CONTOH 2: MULTIPLE PARAMETER")
print("=" * 50)

def perkenalan(nama, umur, kota):
    print(f"Nama saya {nama}")
    print(f"Umur saya {umur} tahun")
    print(f"Saya tinggal di {kota}")

# Panggil dengan urutan parameter yang benar
perkenalan("Andi", 19, "Bandung")
print()

# ============================================================
# CONTOH 3: PARAMETER DENGAN NILAI DEFAULT
# ============================================================

print("=" * 50)
print("CONTOH 3: PARAMETER DEFAULT")
print("=" * 50)

# Parameter dengan nilai default = kalau tidak diisi, pakai default
def pesan_minuman(minuman="Teh", gula="Normal"):
    print(f"Anda memesan {minuman} dengan gula {gula}")

# Panggil tanpa argumen → pakai default semua
pesan_minuman()

# Panggil dengan 1 argumen → minuman diisi, gula default
pesan_minuman("Kopi")

# Panggil dengan 2 argumen → keduanya diisi
pesan_minuman("Jus", "Tanpa Gula")
print()

# ============================================================
# BONUS: PARAMETER POSITIONAL VS KEYWORD
# ============================================================

print("=" * 50)
print("BONUS: POSITIONAL VS KEYWORD")
print("=" * 50)

# Positional: urutan harus benar
print("Positional:")
perkenalan("Siti", 20, "Jakarta")
print()

# Keyword: sebutkan nama parameternya (urutan bebas)
print("Keyword (urutan bebas):")
perkenalan(kota="Surabaya", nama="Rudi", umur=21)