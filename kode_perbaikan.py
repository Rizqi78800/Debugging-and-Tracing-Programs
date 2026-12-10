def hitung_total(daftar_halaman):
    # Validasi: data kosong atau ada nilai bukan bilangan bulat positif
    if not isinstance(daftar_halaman, (list, tuple)) or len(daftar_halaman) == 0: # perbaikan 3: cek tipe data list/tuple
        print("Data kosong atau bukan list. Total tidak dihitung.")
        return None
    for h in daftar_halaman:
        if isinstance(h, bool) or not isinstance(h, int) or h <= 0: # perbaikan 4: tolak nilai boolean
            print("Data tidak valid:", h, "- total tidak dihitung.")
            return None

    total = 0
    for halaman in daftar_halaman:   # perbaikan 1: semua elemen diproses
        biaya = halaman * 500        # perbaikan 2: dikali, bukan ditambah
        print("Biaya:", biaya)
        total = total + biaya
    return total


daftar_kasus = [
    ("1 (Normal)", [10, 20, 15]),
    ("2 (Satu elemen)", [7]),
    ("3 (Kosong)", []),
    ("4 (Nol)", [10, 0, 15]),
    ("5 (Negatif)", [10, -5, 15]),
    ("6 (Desimal)", [10, 2.5, 15]),
    ("7 (Teks)", [10, "dua", 15]),
]

for nama_kasus, halaman in daftar_kasus:
    print("Kasus", nama_kasus, "| Input:", halaman)
    total = hitung_total(halaman)
    if total is not None:
        print("Total:", total)
    print()