"""
STUDI KASUS: PROGRAM KASIR SEDERHANA (TANPA FUNGSI)
===================================================
File: studi_kasus_kasir.py

Program ini mensimulasikan kasir warung sederhana.
Semua kode ditulis linear (tanpa def) supaya sesuai
materi modul: operator, percabangan, perulangan.

KONSEP YANG DIPAKAI:
- while True      → perulangan utama
- for             → menampilkan daftar barang & struk
- enumerate()     → memberi nomor urut barang
- break           → keluar dari perulangan
- continue        → skip kalau input tidak valid
- if/elif/else    → logika percabangan
- operator        → +, -, *, >=, <=
- f-string        → mencetak output rapi
"""

# ============================================================
# DATA BARANG
# ============================================================

# List berisi tuple: (nama barang, harga)
daftar_barang = [
    ("Kopi", 5000),
    ("Teh", 4000),
    ("Roti", 8000),
    ("Air Mineral", 3000),
    ("Mie Instan", 3500),
]

# List kosong untuk menyimpan barang yang dibeli
keranjang = []

# ============================================================
# PROGRAM UTAMA
# ============================================================

print("=" * 50)
print("SELAMAT DATANG DI WARUNG SEDERHANA")
print("=" * 50)

# Perulangan utama: terus melayani sampai user pilih 0
while True:
    # Tampilkan menu barang
    print("\n=== DAFTAR BARANG ===")
    # enumerate(start=1) → nomor mulai dari 1
    for i, (nama, harga) in enumerate(daftar_barang, start=1):
        print(f"{i}. {nama:<15} Rp {harga}")
    print("0. Selesai belanja")

    # Minta pilihan user
    pilihan = input("\nPilih nomor barang (0 untuk selesai): ")

    # Kalau pilih 0 → selesai belanja
    if pilihan == "0":
        print("\nTerima kasih sudah berbelanja!")
        break   # keluar dari while

    # Validasi: pilihan harus angka
    # .isdigit() → True kalau semua karakter angka
    if not pilihan.isdigit():
        print("❌ Pilihan harus berupa angka!")
        continue   # skip ke iterasi berikutnya

    # Ubah teks jadi angka
    pilihan_int = int(pilihan)

    # Validasi: nomor barang harus ada di daftar
    if pilihan_int < 1 or pilihan_int > len(daftar_barang):
        print("❌ Nomor barang tidak valid!")
        continue

    # Ambil barang yang dipilih
    # Index list mulai dari 0, jadi kurangi 1
    nama, harga = daftar_barang[pilihan_int - 1]

    # Tanya jumlah barang
    jumlah_str = input(f"Berapa {nama}? ")
    if not jumlah_str.isdigit():
        print("❌ Jumlah harus berupa angka!")
        continue

    jumlah = int(jumlah_str)
    if jumlah <= 0:
        print("❌ Jumlah harus lebih dari 0!")
        continue

    # Hitung subtotal dan simpan ke keranjang
    subtotal = harga * jumlah
    keranjang.append((nama, harga, jumlah, subtotal))
    print(f"✅ {nama} x{jumlah} = Rp {subtotal}")

# ============================================================
# TAMPILKAN STRUK
# ============================================================

print("\n" + "=" * 50)
print("STRUK BELANJA")
print("=" * 50)

# Kalau keranjang kosong, tidak perlu hitung
if len(keranjang) == 0:
    print("Anda tidak membeli apa-apa.")
else:
    # Tampilkan setiap item di keranjang
    total = 0
    for nama, harga, jumlah, subtotal in keranjang:
        print(f"{nama:<15} x{jumlah:<3} @Rp {harga:<7} = Rp {subtotal}")
        total += subtotal   # tambahkan ke total

    print("-" * 50)
    print(f"TOTAL BELANJA: Rp {total}")
    print("=" * 50)

    # ========================================================
    # PROSES PEMBAYARAN
    # ========================================================

    # Terus tanya uang sampai cukup
    while True:
        bayar_str = input("\nMasukkan uang yang dibayarkan: Rp ")
        if not bayar_str.isdigit():
            print("❌ Uang harus berupa angka!")
            continue

        bayar = int(bayar_str)

        # Cek uang cukup atau tidak
        if bayar < total:
            kekurangan = total - bayar
            print(f"❌ Uang kurang Rp {kekurangan}. Silakan coba lagi.")
            continue

        # Kalau cukup → hitung kembalian
        kembalian = bayar - total
        print(f"\n✅ Pembayaran berhasil!")
        print(f"Uang dibayar : Rp {bayar}")
        print(f"Kembalian    : Rp {kembalian}")
        print("\nTerima kasih, datang lagi ya! 🙏")
        break   # keluar dari while pembayaran