"""
STUDI KASUS: KALKULATOR SEDERHANA DENGAN WHILE
==============================================
File: kalkulator.py

Program ini memungkinkan pengguna melakukan operasi matematika
(penjumlahan, pengurangan, perkalian, pembagian) BERULANG KALI
menggunakan perulangan while.

Program akan berhenti ketika pengguna memilih opsi keluar (5).

KONSEP YANG DIPAKAI:
- while True     → perulangan tanpa henti
- break          → untuk keluar dari perulangan
- continue       → untuk skip ke iterasi berikutnya
- if/elif/else   → percabangan untuk memilih operasi
- input()        → membaca input pengguna
- float()        → mengubah teks jadi angka desimal
"""


def kalkulator():
    """Kalkulator sederhana dengan while loop."""
    print("=== Kalkulator Sederhana ===")

    # while True → jalan terus sampai ada break
    while True:
        print("\nPilih operasi:")
        print("1. Penjumlahan")
        print("2. Pengurangan")
        print("3. Perkalian")
        print("4. Pembagian")
        print("5. Keluar")

        pilihan = input("Masukkan pilihan (1-5): ")

        # Cek pilihan keluar
        if pilihan == "5":
            print("Terima kasih! Program selesai.")
            break   # keluar dari while

        # Cek apakah pilihan valid (1-4)
        if pilihan in ["1", "2", "3", "4"]:
            # float() → ubah input (teks) jadi angka desimal
            # try/except → tangkap error kalau user ketik bukan angka
            try:
                a = float(input("Masukkan angka pertama: "))
                b = float(input("Masukkan angka kedua: "))
            except ValueError:
                print("Error: Input harus berupa angka!")
                continue   # skip ke iterasi berikutnya

            # Tentukan operasi berdasarkan pilihan
            if pilihan == "1":
                hasil = a + b
                operasi = "+"
            elif pilihan == "2":
                hasil = a - b
                operasi = "-"
            elif pilihan == "3":
                hasil = a * b
                operasi = "x"
            elif pilihan == "4":
                # Cek pembagian dengan nol
                if b == 0:
                    print("Error: Pembagian dengan nol tidak diperbolehkan.")
                    continue   # skip ke iterasi berikutnya
                hasil = a / b
                operasi = "÷"

            print(f"\nHasil: {a} {operasi} {b} = {hasil}")

        else:
            # Pilihan tidak valid (bukan 1-5)
            print("Pilihan tidak valid! Silakan coba lagi.")


# ============================================================
# JALANKAN PROGRAM
# ============================================================

if __name__ == "__main__":
    kalkulator()