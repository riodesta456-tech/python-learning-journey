"""
DICTIONARY DASAR
================
File: dictionary_dasar.py

Dictionary (dict) = kumpulan pasangan KEY : VALUE.
Ditulis dengan kurung kurawal { }.
Setiap KEY harus UNIK.

Cocok untuk data seperti profil pengguna, pemetaan kode-nama,
atau produk-harga.
"""

# ============================================================
# MEMBUAT DICTIONARY
# ============================================================

print("=" * 50)
print("MEMBUAT DICTIONARY")
print("=" * 50)

# Bentuk 1: satu baris
x = {"nama": "Budi", "umur": 50, "tinggi_badan": 155.5}
print(f"Satu baris: {x}")

# Bentuk 2: bertingkat (lebih mudah dibaca)
x = {
    "nama": "Budi",
    "umur": 50,
    "tinggi_badan": 155.5
}
print(f"Bertingkat: {x}")
print()

# ============================================================
# MENGAKSES VALUE
# ============================================================

print("=" * 50)
print("MENGAKSES VALUE")
print("=" * 50)

menteri = {"nama": "Budi", "umur": 50}

# Akses value lewat key
print(f"menteri['nama'] = {menteri['nama']}")
print()

# Akses beberapa key sekaligus
mahasiswa = {
    "nama": "Irfan",
    "jurusan": "Informatika",
    "angkatan": 2020
}

print(f"mahasiswa['nama']    = {mahasiswa['nama']}")
print(f"mahasiswa['jurusan'] = {mahasiswa['jurusan']}")
print(f"mahasiswa['angkatan'] = {mahasiswa['angkatan']}")
print()

# Pakai di f-string
kalimat = (
    f"Mahasiswa bernama {mahasiswa['nama']} "
    f"berasal dari jurusan {mahasiswa['jurusan']} "
    f"angkatan {mahasiswa['angkatan']}."
)
print(kalimat)
print()

# ============================================================
# DICTIONARY DENGAN VALUE BERUPA LIST
# ============================================================

print("=" * 50)
print("DICTIONARY DENGAN VALUE LIST")
print("=" * 50)

# Satu key bisa menyimpan BANYAK value (list)
mahasiswa = {
    "nama": ["Irfan", "Budi"],
    "jurusan": ["Informatika", "Teknik Elektro"],
    "angkatan": [2020, 2021]
}

# Akses value di dalam list → tambah index
print(f"mahasiswa['jurusan'][0]  = {mahasiswa['jurusan'][0]}")
print(f"mahasiswa['angkatan'][1] = {mahasiswa['angkatan'][1]}")

kalimat = (
    f"Mahasiswa bernama {mahasiswa['nama'][1]} "
    f"berasal dari jurusan {mahasiswa['jurusan'][0]} "
    f"angkatan {mahasiswa['angkatan'][0]}."
)
print(kalimat)
print()

# ============================================================
# MENGUBAH DATA DICTIONARY
# ============================================================

print("=" * 50)
print("MENGUBAH DATA DICTIONARY")
print("=" * 50)

menteri = {"nama": "Budi", "umur": 50}
print(f"Sebelum ubah: {menteri}")

# Ubah value dengan key yang sama
menteri["nama"] = "Irfan"
print(f"Setelah ubah: {menteri}")
print()

# ============================================================
# BONUS: MENAMBAH KEY BARU
# ============================================================

print("=" * 50)
print("BONUS: MENAMBAH KEY BARU")
print("=" * 50)

menteri = {"nama": "Budi", "umur": 50}
print(f"Sebelum: {menteri}")

# Kalau key belum ada → otomatis DITAMBAH
menteri["jabatan"] = "Menteri"
print(f"Setelah tambah: {menteri}")