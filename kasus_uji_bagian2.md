# Kasus Uji Bagian 2

Dokumen ini digunakan sebagai bukti pengujian unit program untuk Bagian 2.

## Informasi Umum

- Program yang diuji: `bagian2.py`
- File pengujian otomatis: `test_bagian2.py`
- File riwayat hasil: `hasil_bagian2.json`

## Skenario Uji Manual

| No | Skenario | Input | Hasil yang Diharapkan |
|----|----------|-------|------------------------|
| 1 | Menghitung luas dan keliling persegi | Pilih `1`, sisi `4` | Luas `16.00`, keliling `16.00` |
| 2 | Menghitung luas dan keliling persegi panjang | Pilih `2`, panjang `6`, lebar `3` | Luas `18.00`, keliling `18.00` |
| 3 | Menghitung luas dan keliling segitiga sama sisi | Pilih `3`, sisi `4` | Luas `6.93`, keliling `12.00` |
| 4 | Menampilkan riwayat perhitungan | Pilih `4` | Riwayat perhitungan tampil di layar |
| 5 | Menyimpan riwayat ke file | Lakukan satu perhitungan | File `hasil_bagian2.json` terbentuk |
| 6 | Menyimpan riwayat ke database | Lakukan satu perhitungan | Data tersimpan pada tabel `riwayat_bangun_datar` |
| 7 | Menangani input tidak valid | Isi pilihan selain `1-5` atau ukuran `<= 0` | Program menampilkan pesan error tanpa crash |

## Langkah Uji Manual

1. Buka terminal pada folder project.
2. Jalankan perintah `python bagian2.py`.
3. Masukkan pilihan bangun datar sesuai skenario uji.
4. Masukkan nilai sisi atau ukuran sesuai skenario.
5. Cocokkan hasil perhitungan dengan nilai yang diharapkan.
6. Pilih menu `4` untuk memeriksa riwayat.
7. Pastikan file `hasil_bagian2.json` dibuat dan berisi data hasil hitung.
8. Periksa tabel database `riwayat_bangun_datar` untuk memastikan data tersimpan.

Perintah cek database:

```powershell
C:\xampp\mysql\bin\mysql.exe -u root -P 3307 sertifikasi_db -e "SELECT * FROM riwayat_bangun_datar;"
```

## Uji Otomatis

Jalankan perintah berikut:

```powershell
python -m unittest test_bagian2.py
```

Hasil yang diharapkan:

```text
.......
----------------------------------------------------------------------
Ran 7 tests in ...

OK
```

## Ringkasan Hasil Uji

| No | Jenis Uji | Status |
|----|-----------|--------|
| 1 | Uji Persegi | Lulus |
| 2 | Uji Persegi Panjang | Lulus |
| 3 | Uji Segitiga Sama Sisi | Lulus |
| 4 | Uji Factory Function | Lulus |
| 5 | Uji Format Nilai | Lulus |
| 6 | Uji Simpan/Baca Riwayat | Lulus |
| 7 | Uji Konstanta Tabel Riwayat Database | Lulus |
