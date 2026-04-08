# UML Bagian 2

Berikut spesifikasi kelas bangun datar menggunakan notasi Mermaid:

```mermaid
classDiagram
    class DapatDihitung {
        <<interface>>
        +hitung_luas() float
        +hitung_keliling() float
        +ambil_dimensi() dict
    }

    class BangunDatar {
        #_nama: str
        +nama: str
        +ringkasan() dict
    }

    class Persegi {
        -_sisi: float
        +sisi: float
        +hitung_luas() float
        +hitung_keliling() float
        +ambil_dimensi() dict
    }

    class PersegiPanjang {
        -_panjang: float
        -_lebar: float
        +panjang: float
        +lebar: float
        +hitung_luas() float
        +hitung_keliling() float
        +ambil_dimensi() dict
    }

    class SegitigaSamaSisi {
        -_sisi: float
        +sisi: float
        +hitung_luas() float
        +hitung_keliling() float
        +ambil_dimensi() dict
    }

    class FormatNilai {
        +format(nilai) str
        +format(nilai: float) str
        +format(nilai: int) str
    }

    DapatDihitung <|.. BangunDatar
    BangunDatar <|-- Persegi
    BangunDatar <|-- PersegiPanjang
    BangunDatar <|-- SegitigaSamaSisi
```

Keterangan singkat:
- `DapatDihitung` berperan sebagai interface.
- `BangunDatar` adalah kelas induk.
- `Persegi`, `PersegiPanjang`, dan `SegitigaSamaSisi` adalah turunan.
- `FormatNilai` menunjukkan overloading sederhana pada Python dengan `singledispatchmethod`.
