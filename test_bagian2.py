"""Unit test untuk program Bagian 2."""

import unittest
from math import sqrt
from pathlib import Path

from bagian2 import (
    NAMA_TABEL_RIWAYAT,
    RIWAYAT_FILE,
    FormatNilai,
    Persegi,
    PersegiPanjang,
    SegitigaSamaSisi,
    baca_riwayat,
    buat_bangun_datar,
    simpan_riwayat,
)


class BangunDatarTest(unittest.TestCase):
    """Kumpulan pengujian untuk perhitungan bangun datar."""

    def tearDown(self):
        if RIWAYAT_FILE.exists():
            RIWAYAT_FILE.unlink()

    def test_persegi(self):
        bangun = Persegi(4)
        self.assertEqual(bangun.hitung_luas(), 16)
        self.assertEqual(bangun.hitung_keliling(), 16)

    def test_persegi_panjang(self):
        bangun = PersegiPanjang(6, 3)
        self.assertEqual(bangun.hitung_luas(), 18)
        self.assertEqual(bangun.hitung_keliling(), 18)

    def test_segitiga_sama_sisi(self):
        bangun = SegitigaSamaSisi(4)
        self.assertAlmostEqual(bangun.hitung_luas(), 4 * sqrt(3))
        self.assertEqual(bangun.hitung_keliling(), 12)

    def test_factory_function(self):
        bangun = buat_bangun_datar("2", [8, 5])
        self.assertEqual(bangun.nama, "Persegi Panjang")
        self.assertEqual(bangun.hitung_luas(), 40)

    def test_format_nilai(self):
        formatter = FormatNilai()
        self.assertEqual(formatter.format(10), "10")
        self.assertEqual(formatter.format(10.5), "10.50")

    def test_simpan_dan_baca_riwayat(self):
        data = [{"bangun_datar": "Persegi", "dimensi": {"sisi": 5}, "luas": 25, "keliling": 20}]
        simpan_riwayat(data)
        self.assertEqual(baca_riwayat(), data)
        self.assertTrue(Path(RIWAYAT_FILE).exists())

    def test_nama_tabel_riwayat(self):
        self.assertEqual(NAMA_TABEL_RIWAYAT, "riwayat_bangun_datar")


if __name__ == "__main__":
    unittest.main()
