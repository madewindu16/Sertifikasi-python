"""Program demonstrasi Bagian 1 FR.IA.02.

Program ini memenuhi kebutuhan berikut:
1. Menampilkan data tabel database ke layar.
2. Mengubah teks angka menjadi simbol angka.
3. Melakukan sorting dan menentukan ganjil/genap.
4. Menghapus bilangan ganjil atau genap.
5. Menyimpan hasil proses ke file teks sebagai bukti baca/tulis media penyimpan.
"""

import os
from pathlib import Path

import mysql.connector

DATA_AWAL = [
    (1, "dua"),
    (2, "empat"),
    (3, "delapan"),
    (4, "lima"),
    (5, "tujuh"),
    (6, "satu"),
    (7, "tiga"),
    (8, "enam"),
    (9, "sepuluh"),
    (10, "sembilan"),
]

KAMUS_ANGKA = {
    "satu": 1,
    "dua": 2,
    "tiga": 3,
    "empat": 4,
    "lima": 5,
    "enam": 6,
    "tujuh": 7,
    "delapan": 8,
    "sembilan": 9,
    "sepuluh": 10,
}

LAPORAN_FILE = Path("hasil_bagian1.txt")


def hubungkan_db():
    """Membuat koneksi ke database MySQL/MariaDB."""
    try:
        config = {
            "host": os.getenv("DB_HOST", "localhost"),
            "user": os.getenv("DB_USER", "root"),
            "password": os.getenv("DB_PASSWORD", ""),
            "database": os.getenv("DB_NAME", "sertifikasi_db"),
            "port": int(os.getenv("DB_PORT", "3307")),
        }
        return mysql.connector.connect(**config)
    except mysql.connector.Error as err:
        if err.errno == 2003:
            print(
                "Gagal koneksi ke MySQL. Pastikan service MySQL/XAMPP aktif "
                "dan port koneksi sudah benar."
            )
        else:
            print(f"Gagal koneksi database: {err}")
        return None


def format_tabel(headers, rows):
    """Menyusun data menjadi tabel ASCII agar rapi saat ditampilkan."""
    widths = [len(header) for header in headers]
    for row in rows:
        for i, value in enumerate(row):
            widths[i] = max(widths[i], len(str(value)))

    garis = "+" + "+".join("-" * (width + 2) for width in widths) + "+"
    header_line = "|" + "|".join(
        f" {headers[i]:<{widths[i]}} " for i in range(len(headers))
    ) + "|"

    lines = [garis, header_line, garis]
    for row in rows:
        lines.append(
            "|" + "|".join(
                f" {str(row[i]):<{widths[i]}} " for i in range(len(row))
            ) + "|"
        )
    lines.append(garis)
    return "\n".join(lines)


def tampilkan_tabel(judul, headers, rows):
    """Menampilkan judul dan tabel ke layar komputer."""
    hasil = format_tabel(headers, rows)
    print(f"\n{judul}")
    print(hasil)
    return f"{judul}\n{hasil}"


def siapkan_data_awal(cursor, db):
    """Mengosongkan lalu mengisi kembali tabel agar data awal sesuai soal."""
    cursor.execute("DELETE FROM angka_table")
    cursor.executemany(
        "INSERT INTO angka_table (id, angka) VALUES (%s, %s)",
        DATA_AWAL,
    )
    db.commit()


def ambil_data(cursor):
    """Mengambil data awal atau hasil update dari tabel berdasarkan ID."""
    cursor.execute("SELECT id, angka FROM angka_table ORDER BY id ASC")
    return cursor.fetchall()


def update_teks_ke_angka(cursor, db):
    """Mengubah teks angka menjadi simbol angka dengan dictionary."""
    for teks, simbol in KAMUS_ANGKA.items():
        cursor.execute(
            """
            UPDATE angka_table
            SET angka = %s
            WHERE TRIM(LOWER(angka)) = %s
            """,
            (str(simbol), teks),
        )
    db.commit()


def ambil_data_sorting(cursor):
    """Mengurutkan data angka dan menambahkan status ganjil/genap."""
    cursor.execute(
        """
        SELECT id, angka
        FROM angka_table
        WHERE angka REGEXP '^[0-9]+$'
        ORDER BY CAST(angka AS UNSIGNED) ASC
        """
    )

    hasil = []
    for row in cursor.fetchall():
        angka = int(row[1])
        status = "Genap" if angka % 2 == 0 else "Ganjil"
        hasil.append((row[0], angka, status))
    return hasil


def pilih_jenis_hapus():
    """Membaca input pengguna untuk menentukan data yang akan dihapus."""
    print("\nPilih data yang akan dihapus dari database:")
    print("1. Ganjil")
    print("2. Genap")

    pilihan = input("Masukkan pilihan [1/2] (default 1): ").strip()
    if pilihan == "2":
        return "genap"
    return "ganjil"


def pilih_menu():
    """Membaca input pengguna untuk menentukan aksi program."""
    print("MENU PROGRAM BAGIAN 1")
    print("1. Jalankan proses lengkap")
    print("2. Kembalikan data awal saja")

    pilihan = input("Masukkan pilihan [1/2] (default 1): ").strip()
    if pilihan == "2":
        return "restore"
    return "proses"


def konfirmasi_kembalikan_data():
    """Membaca input pengguna untuk mengembalikan tabel ke data awal."""
    pilihan = input(
        "\nApakah data ingin dikembalikan ke data awal? [y/n] (default n): "
    ).strip().lower()
    return pilihan == "y"


def hapus_data(cursor, db, jenis_hapus):
    """Menghapus data ganjil atau genap sesuai pilihan pengguna."""
    if jenis_hapus == "genap":
        kondisi = "CAST(angka AS UNSIGNED) % 2 = 0"
    else:
        kondisi = "CAST(angka AS UNSIGNED) % 2 != 0"

    cursor.execute(
        f"""
        DELETE FROM angka_table
        WHERE angka REGEXP '^[0-9]+$'
        AND {kondisi}
        """
    )
    db.commit()
    return cursor.rowcount


def ambil_data_akhir(cursor):
    """Mengambil data yang tersisa setelah proses hapus selesai."""
    cursor.execute(
        """
        SELECT id, angka
        FROM angka_table
        ORDER BY CAST(angka AS UNSIGNED) ASC, id ASC
        """
    )
    return cursor.fetchall()


def simpan_laporan(isi_laporan):
    """Menyimpan hasil eksekusi program ke file teks."""
    LAPORAN_FILE.write_text("\n\n".join(isi_laporan), encoding="utf-8")


def baca_laporan():
    """Membaca kembali file laporan sebagai bukti proses akses file."""
    return LAPORAN_FILE.read_text(encoding="utf-8")


def main():
    """Menjalankan seluruh proses Bagian 1 sesuai urutan tugas."""
    db = hubungkan_db()
    if not db:
        return

    cursor = None
    isi_laporan = []

    try:
        cursor = db.cursor()

        menu = pilih_menu()
        if menu == "restore":
            siapkan_data_awal(cursor, db)
            data_restore = ambil_data(cursor)
            hasil_restore = tampilkan_tabel(
                "DATA BERHASIL DIKEMBALIKAN KE KONDISI AWAL",
                ["id", "angka"],
                data_restore,
            )
            simpan_laporan([hasil_restore])
            print(f"\nLaporan hasil proses disimpan pada file: {LAPORAN_FILE}")
            return

        siapkan_data_awal(cursor, db)

        data_awal = ambil_data(cursor)
        isi_laporan.append(tampilkan_tabel("1. DATA AWAL", ["id", "angka"], data_awal))

        update_teks_ke_angka(cursor, db)
        data_update = ambil_data(cursor)
        isi_laporan.append(
            tampilkan_tabel("2. HASIL UPDATE KE SIMBOL ANGKA", ["id", "angka"], data_update)
        )

        data_sorting = ambil_data_sorting(cursor)
        isi_laporan.append(
            tampilkan_tabel(
                "3. HASIL SORTING DAN CEK GANJIL/GENAP",
                ["id", "angka", "status"],
                data_sorting,
            )
        )

        jenis_hapus = pilih_jenis_hapus()
        jumlah_hapus = hapus_data(cursor, db, jenis_hapus)
        ringkasan_hapus = (
            f"4. HAPUS BILANGAN {jenis_hapus.upper()}\n"
            f"Jumlah data terhapus: {jumlah_hapus}"
        )
        print(f"\n{ringkasan_hapus}")
        isi_laporan.append(ringkasan_hapus)

        data_akhir = ambil_data_akhir(cursor)
        isi_laporan.append(
            tampilkan_tabel("DATA SETELAH HAPUS", ["id", "angka"], data_akhir)
        )

        if konfirmasi_kembalikan_data():
            siapkan_data_awal(cursor, db)
            data_restore = ambil_data(cursor)
            isi_laporan.append(
                tampilkan_tabel(
                    "DATA BERHASIL DIKEMBALIKAN KE KONDISI AWAL",
                    ["id", "angka"],
                    data_restore,
                )
            )
            print("\nData tabel telah dikembalikan ke kondisi awal.")

        simpan_laporan(isi_laporan)
        print(f"\nLaporan hasil proses disimpan pada file: {LAPORAN_FILE}")
        print("\nISI LAPORAN YANG DIBACA KEMBALI DARI FILE:")
        print(baca_laporan())

    except mysql.connector.Error as err:
        print(f"Terjadi kesalahan database: {err}")
    finally:
        if cursor is not None:
            cursor.close()
        if db.is_connected():
            db.close()


if __name__ == "__main__":
    main()
