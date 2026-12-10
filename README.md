# Tugas 5 - Audit Debugging dan Tracing (IF201)

Algoritma Pemrograman | Semester Ganjil 2026/2027 | Tugas Kelompok

## Deskripsi
Program menghitung biaya layanan fotokopi: **Rp500 per halaman**.
Aturan kasus:
- Data halaman harus **bilangan bulat positif**.
- Tampilkan biaya tiap permintaan dan **total** seluruh biaya.
- Jika data **kosong** atau ada nilai **tidak valid**, tampilkan pesan dan **jangan hitung total**.

## Isi Folder
| File | Keterangan |
|---|---|
| `kode_awal.py` | Kode soal yang sengaja mengandung kesalahan |
| `kode_perbaikan.py` | Kode perbaikan (menjalankan seluruh kasus uji 1-7 secara otomatis) |

## Cara Menjalankan
Butuh Python 3.
```bash
python3 kode_awal.py        # melihat gejala error
python3 kode_perbaikan.py   # menjalankan kode perbaikan untuk semua kasus uji
```

## Daftar Kesalahan pada Kode Awal
| No | Jenis | Lokasi | Akar masalah | Perbaikan |
|---|---|---|---|---|
| 1 | Logika | `range(len(daftar_halaman) - 1)` | Off-by-one: elemen terakhir tidak diproses | `for halaman in daftar_halaman` |
| 2 | Logika | `biaya = halaman + 500` | Operator salah, seharusnya dikali | `halaman * 500` |
| 3 | Logika | seluruh fungsi | Tidak ada validasi bilangan bulat positif | cek data sebelum menghitung |
| 4 | Runtime | `hitung_total([]) / len([])` | `ZeroDivisionError` (0/0); rata-rata juga tidak diminta soal | tolak data kosong, hapus baris rata-rata |

Pemeriksaan sintaks: tidak ditemukan kesalahan sintaks.

Keluaran kode awal:
```
Biaya: 510
Biaya: 520
Total: 1030
ZeroDivisionError: division by zero
```

## Tracing untuk `[10, 20, 15]`
**Kode awal** (`range(2)`, jadi i = 0 dan 1):

| Iterasi | i | halaman | biaya | total sebelum | total sesudah |
|---|---|---|---|---|---|
| 1 | 0 | 10 | 10 + 500 = 510 | 0 | 510 |
| 2 | 1 | 20 | 20 + 500 = 520 | 510 | 1030 |
| - | 2 | (tidak dijalankan) | - | 1030 | return 1030 |

**Kode perbaikan:**

| Iterasi | halaman | biaya | total sebelum | total sesudah |
|---|---|---|---|---|
| 1 | 10 | 10 * 500 = 5000 | 0 | 5000 |
| 2 | 20 | 20 * 500 = 10000 | 5000 | 15000 |
| 3 | 15 | 15 * 500 = 7500 | 15000 | 22500 |

## Hasil Pengujian (Sebelum vs Sesudah)
| No | Kasus | Input | Diharapkan | Sebelum | Status | Sesudah | Status |
|---|---|---|---|---|---|---|---|
| 1 | Normal | `[10, 20, 15]` | 5000, 10000, 7500; Total 22500 | 510, 520; Total 1030 | GAGAL | 5000, 10000, 7500; Total 22500 | LULUS |
| 2 | Satu elemen | `[7]` | 3500; Total 3500 | Total 0 | GAGAL | 3500; Total 3500 | LULUS |
| 3 | Kosong | `[]` | Pesan data kosong | Total 0 (tanpa pesan); `/ len([])` error | GAGAL | Pesan "Data kosong" | LULUS |
| 4 | Nol | `[10, 0, 15]` | Pesan tidak valid | 510, 500; Total 1010 | GAGAL | Pesan "Data tidak valid: 0" | LULUS |
| 5 | Negatif | `[10, -5, 15]` | Pesan tidak valid | 510, 495; Total 1005 | GAGAL | Pesan "Data tidak valid: -5" | LULUS |
| 6 | Desimal | `[10, 2.5, 15]` | Pesan tidak valid | 510, 502.5; Total 1012.5 | GAGAL | Pesan "Data tidak valid: 2.5" | LULUS |
| 7 | Teks | `[10, "dua", 15]` | Pesan tidak valid | 510 lalu `TypeError` | GAGAL | Pesan "Data tidak valid: dua" | LULUS |

## Kesimpulan
Kode awal punya 3 kesalahan logika (off-by-one, operator `+`, tanpa validasi) dan 1 kesalahan runtime (`ZeroDivisionError`). Setelah diperbaiki, seluruh kasus uji lulus sesuai aturan kasus.

## Anggota dan Kontribusi
| Nama | NIM | Kontribusi |
|---|---|---|
| Muhammad Rizqi Ramadhan | 1003260054 | Kasus uji 1-4 |
| Arthur Steavent Hamonangan Simanjuntak | 1003260053 | Kasus uji 5-7 |
