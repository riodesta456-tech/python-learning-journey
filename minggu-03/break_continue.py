"""
BREAK DAN CONTINUE
==================
File: break_continue.py

Dua perintah untuk MENGONTROL perulangan:

- break    → HENTIKAN TOTAL perulangan
             (seperti "STOP! Jangan lanjut!")
- continue → LEWATI iterasi ini, lanjut ke berikutnya
             (seperti "Skip yang ini, lanjut!")

BEDA KUNCI:
- continue: melewati SATU iterasi, perulangan TETAP JALAN
- break:    menghentikan SEMUA iterasi setelahnya
"""

# ============================================================
# BAGIAN 1: CONTINUE — SKIP ITERASI
# ============================================================

print("=" * 50)
print("CONTINUE — SKIP ITERASI")
print("=" * 50)

print("for i in range(1, 5):")
print("    if i == 3: continue")
print("    print(i)")
print()

for i in range(1, 5):
    if i == 3:
        continue   # kalau i = 3, SKIP ke iterasi berikutnya
    print(f"  {i}")

print("\n💡 Angka 3 dilewati, perulangan TETAP LANJUT ke 4")
print()

# ============================================================
# BAGIAN 2: BREAK — HENTIKAN PAKSA
# ============================================================

print("=" * 50)
print("BREAK — HENTIKAN PAKSA")
print("=" * 50)

print("for i in range(1, 5):")
print("    if i == 3: break")
print("    print(i)")
print()

for i in range(1, 5):
    if i == 3:
        break   # kalau i = 3, HENTIKAN perulangan
    print(f"  {i}")

print("\n⚠️  Perulangan BERHENTI TOTAL saat i = 3 — angka 4 tidak diproses")
print()

# ============================================================
# BAGIAN 3: BREAK UNTUK PENCARIAN
# ============================================================

# Kegunaan paling umum break: mencari sesuatu.
# Begitu ketemu, langsung berhenti (tidak perlu cek sisanya).

print("=" * 50)
print("BREAK UNTUK PENCARIAN")
print("=" * 50)

angka = [10, 20, 30, 40, 50]
target = 30

print(f"angka = {angka}, target = {target}")
print("Mencari target...")

for i, n in enumerate(angka):
    print(f"  Cek indeks {i}: {n}")
    if n == target:
        print(f"  ✅ Ditemukan di indeks {i}!")
        break   # berhenti, tidak perlu cek sisanya
print()