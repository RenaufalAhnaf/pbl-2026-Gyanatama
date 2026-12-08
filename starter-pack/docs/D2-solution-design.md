# D2 — System & Solution Design

**Project**: Digital Problem Framing Mini Project — [Nama Unit Usaha]
**Tim**: [Nama anggota] | **Tanggal**: [DD/MM/YYYY] | **Versi**: [v1.0]
**Template**: TPL-02

> **Petunjuk**: Hapus teks dalam `[...]` setelah diisi.
> Worksheet terkait: WS05, WS06, WS07

---

## 1. Daftar Kebutuhan (User Story)

| # | User Story | Prioritas |
|---|---|---|
| 1 | Sebagai [Kasir Laundry Mamikha], saya ingin [mencatatan rincian lembar pakaian pada nota tertulis atau sistem digital dan penghitungan ulang jumlah lembar sebelum diserahkan kembali ke customer.] sehingga [saya bisa memverifikasi apakah baju yang hilang tersebut benar-benar ada di manifes masuk laundry.] | [Tinggi/Sedang/Rendah] |
| 2 | Sebagai [Mas Harley (owner laundry)], saya ingin [mencatat pemakaian pelicin dan bahan setrika per periode atau per order.] sehingga [saya bisa memastikan takaran sesuai standar dan tidak terlalu sedikit sehingga hasil kurang rapi.] | [Tinggi/Sedang/Rendah] |
| 3 | Sebagai [Mas Harley (owner laundry)], saya ingin [melihat rekap kasus barang tertukar per periode] sehingga [menemukan pola penyebab (misalnya pada jam sibuk atau karyawan tertentu) dan memperbaiki prosedur.] | [Tinggi/Sedang/Rendah] |
| 4 | *(tambah jika perlu)* | |

## 2. Kriteria Penerimaan

| # | Kriteria Penerimaan (terukur & dapat diuji) |
|---|---|
| 1 | [Kondisi yang dapat diperiksa, mis. "sistem menampilkan total dalam < 2 detik"] |
| 2 | |
| 3 | |

## 3. Success Metrics

| Metrik | Baseline (Sekarang) | Target | Cara Mengukur |
|---|---|---|---|
| [Durasi pelayanan transaksi per pelanggan] | [60 detik] | [30 detik] | [Stopwatch sampel 10 transaksi] |
| [Durasi rekapitulasi harian pemilik] | [10 menit] | [5 menit] | [Wawancara & uji coba langsung] |

## 4. Desain Solusi

### 4.1 Konsep Solusi (ringkasan)

_[Satu paragraf bagaimana prototispe menjawab masalah dari D1]_

### 4.2 Peta Komponen (IPO)

```
Input  ──▶  Proses  ──▶  Output
  │                           │
  └───── Data/Penyimpanan ────┘
```

- **Input**: [apa data yang masuk]
- **Proses**: [apa yang dilakukan sistem]
- **Output**: [apa hasil yang keluar]
- **Data/Penyimpanan**: [di mana data disimpan, mis. file CSV]

### 4.3 Flowchart & Pseudocode

_[Tempel flowchart di `assets/` dan tulis pseudocode di bawah]_

```
[PSEUDOCODE]
```

## 5. Hasil Validasi Pemilik Usaha

- **Tanggal validasi**: [DD/MM/YYYY]
- **Feedback pemilik**: [...]
- **Perubahan setelah validasi**: [...]

---

**Status**: ⬜ Draf → ⬜ Review Tim → ⬜ Validasi Pemilik → ⬜ Final (GATE 1)