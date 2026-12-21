"""
MAIN - Program utama tim
PBL Level 1 | BERKAS INI DIISI OLEH MAHASISWA

Cara menjalankan (Python 3.10+):
    python src/main.py

Tiga hal yang kalian kerjakan di berkas ini:
    1. Daftarkan tabel data (nama tabel dan kolom) sesuai desain D2/WS07.
    2. Tulis fungsi fitur kalian sendiri (logika yang menjawab masalah mitra).
    3. Daftarkan fitur ke menu.

Yang TIDAK perlu kalian kerjakan:
    - Membuat berkas CSV, judul kolom, id otomatis  -> sudah di datastore.py
    - Membuat tampilan tabel, input angka, menu     -> sudah di ui.py
Baca PANDUAN.md untuk daftar fungsi dan contoh pemakaiannya.

Setiap anggota harus bisa menjelaskan seluruh isi berkas ini (dan apa yang
dilakukan tiap fungsi dari datastore.py/ui.py yang dipanggil) pada Gate 2.
Catat pemakaian template dan bantuan AI pada TPL-07.
"""

import datastore as ds
import ui


# ===========================================================================
# 1. DAFTARKAN TABEL DATA                                   <- TODO TIM
# ===========================================================================
# Satu baris per tabel. Kolom pertama WAJIB "id".
# Contoh di bawah hanya penanda tempat. Ganti sesuai desain kalian.

ds.siapkan_tabel("pelanggan", ["id", "nama_pelanggan", "no_hp", "alamat"])
ds.siapkan_tabel("layanan", ["id", "nama_layanan", "harga_per_kg", "estimasi_waktu"])
ds.siapkan_tabel("transaksi", ["id", "id_pelanggan", "id_layanan", "berat_kg", "total_harga"])

def isi_data_contoh():
    """Isi 3 layanan contoh hanya bila tabel layanan masih kosong."""
    if not ds.semua("layanan"):
        ds.tambah("layanan", {"nama_layanan": "Cuci Kering", "harga_per_kg": "5000", "estimasi_waktu": "48"})
        ds.tambah("layanan", {"nama_layanan": "Cuci Setrika", "harga_per_kg": "7000", "estimasi_waktu": "72"})
        ds.tambah("layanan", {"nama_layanan": "Express", "harga_per_kg": "12000", "estimasi_waktu": "6"})


def daftar_transaksi_lengkap(data_transaksi):
    """Tambahkan kolom nama pelanggan, nama layanan, dan total rupiah ke data
    transaksi (gabung tiga tabel lewat kamus)."""
    nama_pel = {p["id"]: p["nama_pelanggan"] for p in ds.semua("pelanggan")}
    nama_lay = {l["id"]: l["nama_layanan"] for l in ds.semua("layanan")}
    hasil = []
    for t in data_transaksi:
        baris = dict(t)
        baris["pelanggan"] = nama_pel.get(t["id_pelanggan"], "(dihapus)")
        baris["layanan"] = nama_lay.get(t["id_layanan"], "(dihapus)")
        baris["total"] = ui.rupiah(t["total_harga"])
        hasil.append(baris)
    return hasil
#ds
# ds.siapkan_tabel("tabel_kedua", ["id", "...", "..."])     # tambah bila perlu


# ===========================================================================
# 2. FUNGSI FITUR KALIAN                                    <- TODO TIM
# ===========================================================================
# Satu user story = satu fitur = satu fungsi.
# Kerangka isi fungsi (lihat PANDUAN.md bagian 5):
#   a. Input     : minta data dari pengguna        (ui.input_...)
#   b. Validasi  : cek kondisi error (Control)     (if ... : ui.galat(...); return)
#   c. Proses    : hitung / olah data              (if, for, sum, dsb.)
#   d. Simpan    : tulis ke CSV                    (ds.tambah / ds.ubah / ds.hapus)
#   e. Output    : tampilkan hasil                 (ui.sukses / ui.tampilkan_tabel)

def fitur_1():
    """TODO TIM: ganti nama dan isi fungsi ini.

    Tuliskan di sini (dari D2/WS07):
      - User story  :
      - Input       :
      - Proses      :
      - Output      :
      - Storage     :
      - Control     :
    """
    ui.judul("FITUR 1")
    ui.info("Fitur ini belum dibuat oleh tim.")


# ===========================================================================
# 3. SUSUN MENU                                             <- TODO TIM
# ===========================================================================

def susun_menu():
    # Lihat/Tambah/Cari/Ubah/Hapus siap pakai untuk satu tabel.
    # kolom_angka = kolom yang isinya bilangan bulat (otomatis divalidasi).
    menu = {}
    menu["Fitur 1 (ganti nama menu)"] = fitur_1
    menu.update(ui.buat_menu_crud("data_utama", kolom_angka=["jumlah"]))
    return menu


# ===========================================================================
# PROGRAM UTAMA (tidak perlu diubah)
# ===========================================================================

def main():
    ui.jalankan_menu("NAMA PROGRAM TIM", susun_menu())


if __name__ == "__main__":
    main()
