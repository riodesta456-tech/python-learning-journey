"""
STUDI KASUS: PROGRAM RAPOR SEDERHANA (TANPA FUNGSI)
===================================================
File: studi_kasus_rapor.py

Program ini menghitung nilai akhir siswa dari beberapa komponen
(tugas, UTS, UAS), menentukan grade, dan menampilkan rapor.

Semua ditulis linear (tanpa def) supaya sesuai materi modul.

KONSEP YANG DIPAKAI:
- for             → mengulang untuk setiap siswa
- while           → validasi input
- break/continue  → kontrol alur
- if/elif/else    → penentuan grade & status
- operator        → aritmetika, perbandingan, logika
- list & tuple    → menyimpan data siswa
"""

# ============================================================
# KONSTANTA BOBOT NILAI
# ============================================================

BOBOT_TUGAS = 0.3
BOBOT_UTS = 0.3
BOBOT_UAS = 0.4

# ============================================================
# INPUT JUMLAH SISWA (dengan validasi)
# ============================================================

print("=" * 50)
print("PROGRAM RAPOR SEDERHANA")
print("=" * 50)

# Terus tanya sampai dapat angka yang valid
while True:
    jumlah_str = input("Masukkan jumlah siswa: ")
    if not jumlah_str.isdigit():
        print("❌ Harus berupa angka!")
        continue
    jumlah = int(jumlah_str)
    if jumlah <= 0:
        print("❌ Jumlah harus lebih dari 0!")
        continue
    break

# List kosong untuk menyimpan data semua siswa
data_siswa = []

# ============================================================
# INPUT NILAI TIAP SISWA
# ============================================================

for i in range(jumlah):
    print(f"\n--- Siswa ke-{i + 1} ---")
    nama = input("  Nama: ")

    # --- Input Nilai Tugas ---
    while True:
        tugas_str = input("  Nilai Tugas: ")
        try:
            tugas = float(tugas_str)
        except ValueError:
            print("    ❌ Harus berupa angka!")
            continue
        if tugas < 0 or tugas > 100:
            print("    ❌ Nilai harus antara 0-100!")
            continue
        break   # valid → keluar dari while

    # --- Input Nilai UTS ---
    while True:
        uts_str = input("  Nilai UTS: ")
        try:
            uts = float(uts_str)
        except ValueError:
            print("    ❌ Harus berupa angka!")
            continue
        if uts < 0 or uts > 100:
            print("    ❌ Nilai harus antara 0-100!")
            continue
        break

    # --- Input Nilai UAS ---
    while True:
        uas_str = input("  Nilai UAS: ")
        try:
            uas = float(uas_str)
        except ValueError:
            print("    ❌ Harus berupa angka!")
            continue
        if uas < 0 or uas > 100:
            print("    ❌ Nilai harus antara 0-100!")
            continue
        break

    # --- Hitung Nilai Akhir ---
    # Rumus: (tugas*30%) + (uts*30%) + (uas*40%)
    akhir = (tugas * BOBOT_TUGAS) + (uts * BOBOT_UTS) + (uas * BOBOT_UAS)

    # --- Tentukan Grade ---
    if akhir >= 85:
        grade = "A"
    elif akhir >= 75:
        grade = "B"
    elif akhir >= 65:
        grade = "C"
    elif akhir >= 55:
        grade = "D"
    else:
        grade = "E"

    # --- Tentukan Status Lulus ---
    if akhir >= 65:
        status = "LULUS"
    else:
        status = "TIDAK LULUS"

    # --- Simpan data siswa ke list ---
    # Pakai tuple berisi semua data
    data_siswa.append((nama, tugas, uts, uas, akhir, grade, status))

# ============================================================
# CETAK RAPOR SEMUA SISWA
# ============================================================

print("\n" + "=" * 70)
print("RAPOR KELAS")
print("=" * 70)
print(f"{'No':<4}{'Nama':<15}{'Tugas':<8}{'UTS':<8}{'UAS':<8}"
      f"{'Akhir':<8}{'Grade':<7}{'Status':<12}")
print("-" * 70)

# Perulangan untuk menampilkan setiap siswa
for i, siswa in enumerate(data_siswa, start=1):
    # Bongkar tuple jadi variabel-variabel
    nama, tugas, uts, uas, akhir, grade, status = siswa

    print(f"{i:<4}{nama:<15}{tugas:<8.1f}{uts:<8.1f}{uas:<8.1f}"
          f"{akhir:<8.2f}{grade:<7}{status:<12}")

# ============================================================
# HITUNG STATISTIK KELAS
# ============================================================

print("-" * 70)

# Hitung rata-rata kelas
total_akhir = 0
for siswa in data_siswa:
    total_akhir += siswa[4]   # index 4 = nilai akhir

rata_kelas = total_akhir / len(data_siswa)

# Hitung jumlah lulus dan tidak lulus
jumlah_lulus = 0
for siswa in data_siswa:
    if siswa[6] == "LULUS":   # index 6 = status
        jumlah_lulus += 1

jumlah_tidak_lulus = len(data_siswa) - jumlah_lulus

print(f"Rata-rata kelas     : {rata_kelas:.2f}")
print(f"Jumlah lulus        : {jumlah_lulus}")
print(f"Jumlah tidak lulus  : {jumlah_tidak_lulus}")
print("=" * 70)