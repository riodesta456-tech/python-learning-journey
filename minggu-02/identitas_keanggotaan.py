"""
OPERATOR IDENTITAS & KEANGGOTAAN
================================
File: identitas_keanggotaan.py

1. IDENTITAS (is, is not)
   → mengecek apakah dua variabel menunjuk OBJEK YANG SAMA di memori
   → beda dengan == yang mengecek NILAI

   Analogi:
   - Andi dan Budi punya buku FOTOKOPI (isi sama, objek beda)
     → a == b (True), tapi a is b (False)
   - Andi dan Cici menunjuk BUKU YANG SAMA
     → a == c (True), dan a is c (True)

2. KEANGGOTAAN (in, not in)
   → mengecek apakah sesuatu ADA di dalam kumpulan
   → berguna untuk list, string, tuple, dll.
"""

# ============================================================
# BAGIAN 1: OPERATOR IDENTITAS
# ============================================================

print("=" * 50)
print("OPERATOR IDENTITAS (is, is not)")
print("=" * 50)

a = [1, 2, 3]
b = [1, 2, 3]    # isi sama, tapi objek BEDA
c = a            # c menunjuk objek yang SAMA dengan a

print(f"a = {a}")
print(f"b = {b}")
print(f"c = a → c = {c}")
print()

print(f"a == b : {a == b}   # True (nilai sama)")
print(f"a is b : {a is b}   # False (objek beda)")
print(f"a is c : {a is c}   # True (objek sama)")
print()

print("💡 '==' membandingkan NILAI, 'is' membandingkan IDENTITAS OBJEK")
print()

# ============================================================
# BAGIAN 2: OPERATOR KEANGGOTAAN
# ============================================================

print("=" * 50)
print("OPERATOR KEANGGOTAAN (in, not in)")
print("=" * 50)

buah = ["apel", "jeruk", "mangga"]

print(f"buah = {buah}")
print(f"'apel' in buah      : {'apel' in buah}")       # True
print(f"'pisang' in buah    : {'pisang' in buah}")     # False
print(f"'pisang' not in buah: {'pisang' not in buah}") # True
print()

# Bisa juga untuk string (teks)
print("Pada string:")
kalimat = "Halo dunia"
print(f"kalimat = '{kalimat}'")
print(f"'dunia' in kalimat   : {'dunia' in kalimat}")   # True
print(f"'python' in kalimat  : {'python' in kalimat}")  # False
print()