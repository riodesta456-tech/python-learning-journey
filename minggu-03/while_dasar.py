"""
PERULANGAN WHILE DASAR
======================
File: while_dasar.py

while = uncounted loop (perulangan yang TIDAK TERHITUNG)
Dipakai kalau JUMLAH perulangan tidak tentu,
tergantung KONDISI.

Bentuk umum:
    while kondisi:
        # kode yang diulang

Cara baca: "Selama kondisi masih benar, lakukan..."

BEDA DENGAN FOR:
- for:   kita TAHU mau berapa kali (misal 10 kali)
- while: kita TIDAK TAHU, tergantung kondisi
         (misal "selama user masih mau ulang")
"""

# ============================================================
# BAGIAN 1: WHILE DENGAN KONDISI
# ============================================================

print("=" * 50)
print("WHILE DENGAN KONDISI")
print("=" * 50)

# Kondisi awal: jawab = 'ya'
jawab = 'ya'
hitung = 0

# Simulasi: jawab 'ya' 3 kali, lalu 'tidak'
# (agar bisa dijalankan otomatis tanpa input)
simulasi = ['ya', 'ya', 'ya', 'tidak']
index = 0

# while jawab == 'ya': → "selama jawaban masih 'ya', lakukan:"
while jawab == 'ya':
    hitung += 1
    jawab = simulasi[index]   # ambil jawaban simulasi
    print(f"  Iterasi {hitung}: jawab = '{jawab}'")
    index += 1

print(f"\nTotal perulangan: {hitung}")
print("💡 Perulangan berhenti karena kondisi 'jawab == ya' tidak terpenuhi")
print()

# ============================================================
# BAGIAN 2: WHILE DENGAN BREAK
# ============================================================

# Alternatif: while True (selalu benar) lalu break untuk berhenti.
# HATI-HATI: while True akan jalan TERUS kalau tidak ada break!
# Pastikan selalu ada jalan keluar.

print("=" * 50)
print("WHILE DENGAN BREAK")
print("=" * 50)

jawab = 'ya'
hitung = 0
simulasi = ['ya', 'ya', 'tidak']
index = 0

while True:
    print(f"  jawab = '{jawab}'")
    hitung += 1
    jawab = simulasi[index]
    index += 1
    if jawab == 'tidak':
        break   # kalau jawab 'tidak', STOP total

print(f"\nTotal perulangan: {hitung}")
print("⚠️  Perulangan berhenti HANYA jika jawaban 'tidak'")
print()

# ============================================================
# BAGIAN 3: VERSI INTERAKTIF (uncomment untuk mencoba)
# ============================================================

# Uncomment baris di bawah untuk mode interaktif:
#
# print("=" * 50)
# print("WHILE INTERAKTIF")
# print("=" * 50)
#
# jawab = 'ya'
# hitung = 0
#
# while jawab == 'ya':
#     hitung += 1
#     jawab = input("Ulang lagi tidak? (ya/tidak): ")
#
# print(f"Total perulangan: {hitung}")