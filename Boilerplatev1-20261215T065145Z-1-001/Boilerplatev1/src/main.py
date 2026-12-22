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

# ds.siapkan_tabel("tabel_kedua", ["id", "...", "..."])     # tambah bila perlu

def isi_data_contoh():
    """Isi 2 layanan contoh hanya bila tabel layanan masih kosong."""
    if not ds.semua("layanan"):
        ds.tambah("layanan", {"nama_layanan": "Pakaian Biasa", "harga_per_kg": "6000", "estimasi_waktu": "48"})
        ds.tambah("layanan", {"nama_layanan": "Cuci Berat", "harga_per_kg": "10000", "estimasi_waktu": "72"})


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

def transaksi_baru():
    """User story: Sebagai admin, saya ingin mencatat pesanan laundry
    agar total biaya dihitung otomatis dan tidak salah hitung.

    IPO
      Input   : id pelanggan, id layanan, berat (kg)
      Proses  : cek pelanggan ada -> cek layanan ada -> total = berat x harga per kg
      Output  : rincian pesanan / pesan error
      Storage : tabel transaksi (baris baru)
      Control : id pelanggan tidak ditemukan; id layanan tidak ditemukan;
                berat kurang dari 1 kg
    """
    ui.judul("TRANSAKSI BARU")
    ui.info("Fitur ini sudah diuat oleh tim.")


# a. Input + b. Validasi (Control)
    ui.tampilkan_tabel(ds.semua("pelanggan"), ["id", "nama_pelanggan", "no_hp"])
    id_pel = ui.input_angka("\n  ID pelanggan")
    pelanggan = ds.ambil("pelanggan", id_pel)
    if pelanggan is None:
        ui.galat(f"Pelanggan dengan ID {id_pel} tidak ditemukan.")
        return

    ui.tampilkan_tabel(ds.semua("layanan"), ["id", "nama_layanan", "harga_per_kg", "estimasi_waktu"])
    id_lay = ui.input_angka("\n  ID layanan")
    layanan = ds.ambil("layanan", id_lay)
    if layanan is None:
        ui.galat(f"Layanan dengan ID {id_lay} tidak ditemukan.")
        return

    berat = ui.input_angka("Berat cucian (kg)", minimum=1)

    # c. Proses
    harga = ds.ke_angka(layanan["harga_per_kg"])    # CSV menyimpan teks -> ubah ke angka
    total = berat * harga

    # d. Simpan
    baris = ds.tambah("transaksi", {
        "id_pelanggan": str(id_pel),
        "id_layanan": str(id_lay),
        "berat_kg": str(berat),
        "total_harga": str(total),
    })

    # e. Output
    ui.sukses(f"Transaksi tersimpan dengan id {baris['id']}.")
    ui.tampilkan_rincian({
        "Pelanggan": pelanggan["nama_pelanggan"],
        "Layanan": layanan["nama_layanan"],
        "Berat": f"{berat} kg",
        "Harga per kg": ui.rupiah(harga),
        "Total bayar": ui.rupiah(total),
    }, "Rincian pesanan")


def lihat_transaksi():
    """Tampilkan seluruh riwayat transaksi beserta nama pelanggan dan layanan."""
    ui.judul("RIWAYAT TRANSAKSI")
    data = daftar_transaksi_lengkap(ds.semua("transaksi"))
    ui.tampilkan_tabel(data, ["id", "pelanggan", "layanan", "berat_kg", "total"])


def rekap_transaksi():
    """User story: Sebagai admin, saya ingin melihat ringkasan transaksi
    agar tahu total pendapatan dan layanan mana yang paling diminati.

    IPO
      Input   : (tidak ada)
      Proses  : hitung jumlah transaksi, total kg, total pendapatan,
                transaksi per layanan lalu urutkan
      Output  : ringkasan angka dan daftar layanan terpopuler
      Storage : tidak ada perubahan data (hanya membaca)
      Control : data kosong -> tampilkan pesan, bukan error
    """
    ui.judul("REKAP TRANSAKSI")
    layanan = ds.semua("layanan")
    transaksi = ds.semua("transaksi")
    if not transaksi:
        ui.info("Belum ada data transaksi.")
        return

    # Manipulasi data 1: menjumlahkan kolom angka
    total_kg = sum(ds.ke_angka(t["berat_kg"]) for t in transaksi)
    total_pendapatan = sum(ds.ke_angka(t["total_harga"]) for t in transaksi)
    # Manipulasi data 2: menghitung rata-rata
    rata_rata = total_pendapatan / len(transaksi)
    # Manipulasi data 3: menghitung per kelompok memakai kamus
    jumlah_per_layanan = {}
    for t in transaksi:
        jumlah_per_layanan[t["id_layanan"]] = jumlah_per_layanan.get(t["id_layanan"], 0) + 1
    # Manipulasi data 4: mengurutkan dari terbesar
    urutan = sorted(jumlah_per_layanan.items(), key=lambda x: x[1], reverse=True)

    print(f"  Jumlah jenis layanan     : {len(layanan)}")
    print(f"  Total transaksi          : {len(transaksi)}")
    print(f"  Total cucian             : {total_kg} kg")
    print(f"  Total pendapatan         : {ui.rupiah(total_pendapatan)}")
    print(f"  Rata-rata per transaksi  : {ui.rupiah(rata_rata)}")

    nama_lay = {l["id"]: l["nama_layanan"] for l in layanan}
    tabel = [{"peringkat": str(i), "layanan": nama_lay.get(id_l, "(dihapus)"),
              "jumlah": str(n)} for i, (id_l, n) in enumerate(urutan, 1)]
    ui.tampilkan_tabel(tabel, judul_tabel="Layanan paling sering dipakai")

# ===========================================================================
# 3. SUSUN MENU                                             <- TODO TIM
# ===========================================================================

#def susun_menu():
    # Lihat/Tambah/Cari/Ubah/Hapus siap pakai untuk satu tabel.
    # kolom_angka = kolom yang isinya bilangan bulat (otomatis divalidasi).
    #menu = {}
    #menu["Fitur 1 (ganti nama menu)"] = fitur_1
    #menu.update(ui.buat_menu_crud("data_utama", kolom_angka=["jumlah"]))
    #return menu
def susun_menu():
    menu = {}
    menu["Transaksi baru"] = transaksi_baru
    menu["Riwayat transaksi"] = lihat_transaksi
    menu["Rekap transaksi"] = rekap_transaksi
    # CRUD siap pakai untuk data master (kolom angka divalidasi)
    menu.update(ui.buat_menu_crud("pelanggan"))
    menu.update(ui.buat_menu_crud("layanan", kolom_angka=["harga_per_kg", "estimasi_waktu"]))
    return menu


def main():
    isi_data_contoh()
    ui.jalankan_menu("LAUNDRY KITA - ADMIN", susun_menu())


if __name__ == "__main__":
    main()


# ===========================================================================
# PROGRAM UTAMA (tidak perlu diubah)
# ===========================================================================

def main():
    ui.jalankan_menu("NAMA PROGRAM TIM", susun_menu())


if __name__ == "__main__":
    main()
