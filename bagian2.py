"""Program demonstrasi Bagian 2 FR.IA.02.

Fitur program:
1. Menyediakan spesifikasi kelas bangun datar minimal 3 bentuk.
2. Mengimplementasikan konsep OOP: interface, inheritance, polymorphism,
   property, dan overloading sederhana.
3. Menerima input pilihan bangun datar dan ukuran sisi.
4. Menghitung serta menampilkan luas dan keliling.
5. Menyimpan dan membaca riwayat perhitungan ke media penyimpan.
"""

from __future__ import annotations

import json
import os
from abc import ABC, abstractmethod
from functools import singledispatchmethod
from math import sqrt
from pathlib import Path

import mysql.connector

RIWAYAT_FILE = Path("hasil_bagian2.json")
NAMA_TABEL_RIWAYAT = "riwayat_bangun_datar"


class DapatDihitung(ABC):
    """Interface untuk objek yang bisa dihitung luas dan kelilingnya."""

    @abstractmethod
    def hitung_luas(self) -> float:
        """Mengembalikan nilai luas bangun datar."""

    @abstractmethod
    def hitung_keliling(self) -> float:
        """Mengembalikan nilai keliling bangun datar."""

    @abstractmethod
    def ambil_dimensi(self) -> dict[str, float]:
        """Mengembalikan informasi dimensi bangun datar."""


class BangunDatar(DapatDihitung):
    """Kelas induk bangun datar."""

    def __init__(self, nama: str) -> None:
        self._nama = nama

    @property
    def nama(self) -> str:
        """Mengembalikan nama bangun datar."""
        return self._nama

    def ringkasan(self) -> dict[str, object]:
        """Menghasilkan ringkasan hasil hitung untuk kebutuhan tampilan/simpan."""
        return {
            "bangun_datar": self.nama,
            "dimensi": self.ambil_dimensi(),
            "luas": round(self.hitung_luas(), 2),
            "keliling": round(self.hitung_keliling(), 2),
        }


class Persegi(BangunDatar):
    """Representasi bangun datar persegi."""

    def __init__(self, sisi: float) -> None:
        super().__init__("Persegi")
        self.sisi = sisi

    @property
    def sisi(self) -> float:
        return self._sisi

    @sisi.setter
    def sisi(self, nilai: float) -> None:
        if nilai <= 0:
            raise ValueError("Sisi harus lebih besar dari 0.")
        self._sisi = nilai

    def hitung_luas(self) -> float:
        return self.sisi * self.sisi

    def hitung_keliling(self) -> float:
        return 4 * self.sisi

    def ambil_dimensi(self) -> dict[str, float]:
        return {"sisi": self.sisi}


class PersegiPanjang(BangunDatar):
    """Representasi bangun datar persegi panjang."""

    def __init__(self, panjang: float, lebar: float) -> None:
        super().__init__("Persegi Panjang")
        self.panjang = panjang
        self.lebar = lebar

    @property
    def panjang(self) -> float:
        return self._panjang

    @panjang.setter
    def panjang(self, nilai: float) -> None:
        if nilai <= 0:
            raise ValueError("Panjang harus lebih besar dari 0.")
        self._panjang = nilai

    @property
    def lebar(self) -> float:
        return self._lebar

    @lebar.setter
    def lebar(self, nilai: float) -> None:
        if nilai <= 0:
            raise ValueError("Lebar harus lebih besar dari 0.")
        self._lebar = nilai

    def hitung_luas(self) -> float:
        return self.panjang * self.lebar

    def hitung_keliling(self) -> float:
        return 2 * (self.panjang + self.lebar)

    def ambil_dimensi(self) -> dict[str, float]:
        return {"panjang": self.panjang, "lebar": self.lebar}


class SegitigaSamaSisi(BangunDatar):
    """Representasi bangun datar segitiga sama sisi."""

    def __init__(self, sisi: float) -> None:
        super().__init__("Segitiga Sama Sisi")
        self.sisi = sisi

    @property
    def sisi(self) -> float:
        return self._sisi

    @sisi.setter
    def sisi(self, nilai: float) -> None:
        if nilai <= 0:
            raise ValueError("Sisi harus lebih besar dari 0.")
        self._sisi = nilai

    def hitung_luas(self) -> float:
        return (sqrt(3) / 4) * (self.sisi ** 2)

    def hitung_keliling(self) -> float:
        return 3 * self.sisi

    def ambil_dimensi(self) -> dict[str, float]:
        return {"sisi": self.sisi}


class FormatNilai:
    """Contoh overloading sederhana menggunakan singledispatchmethod."""

    @singledispatchmethod
    def format(self, nilai) -> str:
        return str(nilai)

    @format.register
    def _(self, nilai: float) -> str:
        return f"{nilai:.2f}"

    @format.register
    def _(self, nilai: int) -> str:
        return str(nilai)


def buat_bangun_datar(pilihan: str, ukuran: list[float]) -> BangunDatar:
    """Factory function untuk membuat objek bangun datar dari menu."""
    if pilihan == "1" and len(ukuran) == 1:
        return Persegi(ukuran[0])
    if pilihan == "2" and len(ukuran) == 2:
        return PersegiPanjang(ukuran[0], ukuran[1])
    if pilihan == "3" and len(ukuran) == 1:
        return SegitigaSamaSisi(ukuran[0])
    raise ValueError("Pilihan bangun datar atau jumlah sisi tidak valid.")


def tampilkan_menu() -> None:
    """Menampilkan menu utama program."""
    print("\nMENU BANGUN DATAR")
    print("1. Persegi")
    print("2. Persegi Panjang")
    print("3. Segitiga Sama Sisi")
    print("4. Lihat riwayat perhitungan")
    print("5. Keluar")


def baca_ukuran(pilihan: str) -> list[float]:
    """Membaca input ukuran sesuai jenis bangun datar yang dipilih."""
    if pilihan == "1":
        return [float(input("Masukkan sisi persegi: "))]
    if pilihan == "2":
        panjang = float(input("Masukkan panjang: "))
        lebar = float(input("Masukkan lebar: "))
        return [panjang, lebar]
    if pilihan == "3":
        return [float(input("Masukkan sisi segitiga sama sisi: "))]
    raise ValueError("Pilihan bangun datar tidak tersedia.")


def hubungkan_db():
    """Membuat koneksi ke database MySQL/MariaDB."""
    try:
        return mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "sertifikasi_db"),
            port=int(os.getenv("DB_PORT", "3307")),
        )
    except mysql.connector.Error as err:
        print(f"Gagal koneksi database Bagian 2: {err}")
        return None


def siapkan_tabel_db(conn) -> None:
    """Membuat tabel riwayat perhitungan jika belum tersedia."""
    cursor = conn.cursor()
    cursor.execute(
        f"""
        CREATE TABLE IF NOT EXISTS {NAMA_TABEL_RIWAYAT} (
            id INT AUTO_INCREMENT PRIMARY KEY,
            bangun_datar VARCHAR(100) NOT NULL,
            dimensi JSON NOT NULL,
            luas DECIMAL(10, 2) NOT NULL,
            keliling DECIMAL(10, 2) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.commit()
    cursor.close()


def simpan_riwayat_db(conn, hasil: dict[str, object]) -> None:
    """Menyimpan satu hasil perhitungan ke database."""
    cursor = conn.cursor()
    cursor.execute(
        f"""
        INSERT INTO {NAMA_TABEL_RIWAYAT} (bangun_datar, dimensi, luas, keliling)
        VALUES (%s, %s, %s, %s)
        """,
        (
            str(hasil["bangun_datar"]),
            json.dumps(hasil["dimensi"], ensure_ascii=False),
            float(hasil["luas"]),
            float(hasil["keliling"]),
        ),
    )
    conn.commit()
    cursor.close()


def baca_riwayat_db(conn) -> list[dict[str, object]]:
    """Membaca riwayat perhitungan dari database."""
    cursor = conn.cursor()
    cursor.execute(
        f"""
        SELECT bangun_datar, dimensi, luas, keliling
        FROM {NAMA_TABEL_RIWAYAT}
        ORDER BY id ASC
        """
    )

    hasil = []
    for row in cursor.fetchall():
        hasil.append(
            {
                "bangun_datar": row[0],
                "dimensi": json.loads(row[1]),
                "luas": float(row[2]),
                "keliling": float(row[3]),
            }
        )
    cursor.close()
    return hasil


def simpan_riwayat(riwayat: list[dict[str, object]]) -> None:
    """Menyimpan riwayat perhitungan ke file JSON."""
    RIWAYAT_FILE.write_text(
        json.dumps(riwayat, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def baca_riwayat() -> list[dict[str, object]]:
    """Membaca riwayat perhitungan dari file JSON."""
    if not RIWAYAT_FILE.exists():
        return []
    return json.loads(RIWAYAT_FILE.read_text(encoding="utf-8"))


def tampilkan_riwayat(riwayat: list[dict[str, object]]) -> None:
    """Menampilkan isi riwayat perhitungan dari file."""
    formatter = FormatNilai()

    if not riwayat:
        print("\nRiwayat perhitungan masih kosong.")
        return

    print("\nRIWAYAT PERHITUNGAN")
    for nomor, item in enumerate(riwayat, start=1):
        print(f"{nomor}. Bangun Datar : {item['bangun_datar']}")
        print(f"   Dimensi       : {item['dimensi']}")
        print(f"   Luas          : {formatter.format(float(item['luas']))}")
        print(f"   Keliling      : {formatter.format(float(item['keliling']))}")


def proses_perhitungan(riwayat: list[dict[str, object]], conn) -> None:
    """Melakukan proses input, perhitungan, dan penyimpanan hasil."""
    formatter = FormatNilai()
    pilihan = input("Pilih bangun datar [1-5]: ").strip()

    if pilihan == "4":
        if conn is not None:
            riwayat_db = baca_riwayat_db(conn)
            tampilkan_riwayat(riwayat_db)
        else:
            tampilkan_riwayat(riwayat)
        return
    if pilihan == "5":
        raise SystemExit

    ukuran = baca_ukuran(pilihan)
    bangun = buat_bangun_datar(pilihan, ukuran)

    # Polymorphism: semua turunan BangunDatar diproses dengan antarmuka yang sama.
    hasil = bangun.ringkasan()
    riwayat.append(hasil)
    simpan_riwayat(riwayat)
    if conn is not None:
        simpan_riwayat_db(conn, hasil)

    print("\nHASIL PERHITUNGAN")
    print(f"Bangun Datar : {hasil['bangun_datar']}")
    print(f"Dimensi      : {hasil['dimensi']}")
    print(f"Luas         : {formatter.format(float(hasil['luas']))}")
    print(f"Keliling     : {formatter.format(float(hasil['keliling']))}")
    print(f"Riwayat disimpan di: {RIWAYAT_FILE}")
    if conn is not None:
        print(f"Riwayat juga disimpan di tabel database: {NAMA_TABEL_RIWAYAT}")


def main() -> None:
    """Menjalankan program Bagian 2 secara interaktif."""
    riwayat = baca_riwayat()
    conn = hubungkan_db()

    if conn is not None:
        siapkan_tabel_db(conn)

    try:
        while True:
            try:
                tampilkan_menu()
                proses_perhitungan(riwayat, conn)
            except ValueError as err:
                print(f"Input tidak valid: {err}")
            except SystemExit:
                print("Program selesai.")
                break
    finally:
        if conn is not None and conn.is_connected():
            conn.close()


if __name__ == "__main__":
    main()
