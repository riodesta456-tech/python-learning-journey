# ============================================
# BAGIAN 1: PENGENALAN PYTHON
# ============================================

# print() itu perintah untuk menampilkan tulisan ke layar
print("Python itu sederhana")


# ============================================
# BAGIAN 2: TIPE DATA
# ============================================

# ---------- 2.1 BOOLEAN (benar / salah) ----------
# Boolean cuma punya 2 nilai: True (benar) atau False (salah)

apakah_5_lebih_besar = 5 > 3
print(apakah_5_lebih_besar)      # hasilnya True

apakah_5_lebih_kecil = 5 < 3
print(apakah_5_lebih_kecil)      # hasilnya False

# contoh lain
is_aktif = True
print(is_aktif)                  # hasilnya True


# ---------- 2.2 STRING (teks) ----------
# String itu tulisan. Harus pakai tanda kutip.

print("Universitas Harkat Negeri")     # pakai kutip ganda
print('Universitas Harkat Negeri')     # pakai kutip tunggal (hasilnya sama)

# simpan teks ke dalam variabel
nama = "Irfan Triadi Saputra"
print(nama)

# simpan beberapa data
nim = "20090017"
alamat = "Kabupaten Pemalang"

# tampilkan beberapa variabel sekaligus (pakai koma)
print(nama, nim, alamat)

# tampilkan variabel dicampur dengan tulisan
print("Perkenalkan saya", nama)


# ---------- 2.3 INTEGER (bilangan bulat) ----------
# Integer itu angka bulat (tanpa koma)

print(123)                       # angka langsung
bilangan = 3                     # disimpan ke variabel
print(bilangan)

# integer boleh negatif atau nol
print(-5)
print(0)


# ---------- 2.4 FLOAT (bilangan desimal) ----------
# Float itu angka yang ada komanya (pakai titik di Python)

print(3.14)
suhu = 36.5
harga = 19999.99
print(suhu)
print(harga)

# pembagian di Python selalu hasilnya float
hasil = 7 / 3
print(hasil)                     # hasilnya 2.333333...


# ============================================
# BAGIAN 3: INPUT DAN OUTPUT
# ============================================

# ---------- 3.1 Ambil input dari pengguna ----------
# input() itu perintah untuk minta tulisan dari pengguna
# (di sini kita matikan dulu dengan tanda # biar bisa langsung di-run)

# nama = input("Masukkan nama: ")
# print("Halo,", nama, "!")


# ---------- 3.2 Input angka ----------
# PENTING: input() hasilnya SELALU teks (string)
# Kalau mau jadi angka, harus diubah dulu:
#   int()   = ubah ke bilangan bulat
#   float() = ubah ke bilangan desimal

# umur = int(input("Masukkan umur: "))
# tinggi = float(input("Masukkan tinggi: "))

# kita pakai contoh nilai tetap biar gampang dijalankan
nama = "Irfan"
umur = 23
tinggi = 170.5

print("Nama saya:", nama)
print("Umur saya:", umur)
print("Tinggi saya:", tinggi)


# ---------- 3.3 Tiga cara menampilkan tulisan ----------

# Cara 1: f-string (paling gampang dan modern)
# Tulis huruf f di depan tanda kutip, lalu variabel di dalam { }
print(f"Nama saya {nama}, umur saya {umur} tahun")

# Cara 2: gabung pakai tanda +
# Kalau mau gabung dengan angka, angkanya harus diubah ke teks dulu pakai str()
print("Nama saya " + nama + ", umur saya " + str(umur) + " tahun")

# Cara 3: pakai koma di dalam print()
# Paling gampang, tapi kadang ada spasi berlebih
print("Nama saya", nama, ", umur saya", umur, "tahun")