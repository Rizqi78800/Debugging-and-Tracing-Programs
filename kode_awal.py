def hitung_total(daftar_halaman):
    total = 0
    for i in range(len(daftar_halaman) - 1):
        halaman = daftar_halaman[i]
        biaya = halaman + 500
        print("Biaya:", biaya)
        total = total + biaya
    return total

halaman = [10, 20, 15]
print("Total:", hitung_total(halaman))
print("Rata-rata:", hitung_total([]) / len([]))
