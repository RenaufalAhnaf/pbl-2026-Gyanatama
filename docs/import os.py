import os
import sqlite3
from datetime import datetime
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)
DB_NAME = "laundry.db"

# Daftar harga layanan
LAYANAN = {
    "Cuci Komplit (Cuci + Kering + Setrika)": {"harga": 7000, "satuan": "kg"},
    "Cuci Kering Lipat": {"harga": 5000, "satuan": "kg"},
    "Setrika Saja": {"harga": 5000, "satuan": "kg"},
    "Express 1 Hari": {"harga": 12000, "satuan": "kg"},
    "Bedcover": {"harga": 25000, "satuan": "pcs"},
    "Cuci Sepatu": {"harga": 30000, "satuan": "pcs"},
}


def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS transaksi (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                kode_nota TEXT UNIQUE NOT NULL,
                nama_pelanggan TEXT NOT NULL,
                no_wa TEXT NOT NULL,
                layanan TEXT NOT NULL,
                satuan TEXT NOT NULL,
                jumlah REAL NOT NULL,
                harga_satuan INTEGER NOT NULL,
                total_harga INTEGER NOT NULL,
                status_bayar TEXT NOT NULL,
                status_cucian TEXT NOT NULL,
                catatan TEXT,
                tanggal_masuk TEXT NOT NULL
            )
        """)


@app.route("/", methods=["GET"])
def index():
    keyword = request.args.get("q", "").strip()
    with get_db() as conn:
        if keyword:
            data = conn.execute(
                """
                SELECT * FROM transaksi 
                WHERE nama_pelanggan LIKE ? OR kode_nota LIKE ? OR no_wa LIKE ?
                ORDER BY id DESC
            """,
                (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%"),
            ).fetchall()
        else:
            data = conn.execute(
                "SELECT * FROM transaksi ORDER BY id DESC"
            ).fetchall()

        # Ringkasan statistik
        total_omzet = (
            conn.execute(
                "SELECT SUM(total_harga) FROM transaksi WHERE status_bayar ="
                " 'Lunas'"
            ).fetchone()[0]
            or 0
        )
        belum_lunas = (
            conn.execute(
                "SELECT SUM(total_harga) FROM transaksi WHERE status_bayar ="
                " 'Belum Lunas'"
            ).fetchone()[0]
            or 0
        )
        proses_aktif = conn.execute(
            "SELECT COUNT(*) FROM transaksi WHERE status_cucian != 'Selesai'"
        ).fetchone()[0]

    return render_template(
        "index.html",
        transaksi=data,
        layanan=LAYANAN,
        keyword=keyword,
        total_omzet=total_omzet,
        belum_lunas=belum_lunas,
        proses_aktif=proses_aktif,
    )


@app.route("/tambah", methods=["POST"])
def tambah():
    nama = request.form["nama_pelanggan"]
    no_wa = request.form["no_wa"]
    nama_layanan = request.form["layanan"]
    jumlah = float(request.form["jumlah"])
    status_bayar = request.form["status_bayar"]
    catatan = request.form.get("catatan", "")

    info_layanan = LAYANAN.get(nama_layanan)
    harga_satuan = info_layanan["harga"]
    satuan = info_layanan["satuan"]
    total_harga = int(jumlah * harga_satuan)

    now = datetime.now()
    kode_nota = f"LND-{now.strftime('%y%m%d%H%M%S')}"
    tanggal_masuk = now.strftime("%d-%m-%Y %H:%M")

    with get_db() as conn:
        conn.execute(
            """
            INSERT INTO transaksi (
                kode_nota, nama_pelanggan, no_wa, layanan, satuan,
                jumlah, harga_satuan, total_harga, status_bayar,
                status_cucian, catatan, tanggal_masuk
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
            (
                kode_nota,
                nama,
                no_wa,
                nama_layanan,
                satuan,
                jumlah,
                harga_satuan,
                total_harga,
                status_bayar,
                "Antrian",
                catatan,
                tanggal_masuk,
            ),
        )

    return redirect(url_for("index"))


@app.route("/update_status/<int:id>", methods=["POST"])
def update_status(id):
    status_cucian = request.form["status_cucian"]
    with get_db() as conn:
        conn.execute(
            "UPDATE transaksi SET status_cucian = ? WHERE id = ?",
            (status_cucian, id),
        )
    return redirect(url_for("index"))


@app.route("/toggle_bayar/<int:id>", methods=["POST"])
def toggle_bayar(id):
    with get_db() as conn:
        row = conn.execute(
            "SELECT status_bayar FROM transaksi WHERE id = ?", (id,)
        ).fetchone()
        if row:
            status_baru = (
                "Lunas" if row["status_bayar"] == "Belum Lunas" else "Belum Lunas"
            )
            conn.execute(
                "UPDATE transaksi SET status_bayar = ? WHERE id = ?",
                (status_baru, id),
            )
    return redirect(url_for("index"))


@app.route("/hapus/<int:id>", methods=["POST"])
def hapus(id):
    with get_db() as conn:
        conn.execute("DELETE FROM transaksi WHERE id = ?", (id,))
    return redirect(url_for("index"))


@app.route("/nota/<kode_nota>")
def nota(kode_nota):
    with get_db() as conn:
        trx = conn.execute(
            "SELECT * FROM transaksi WHERE kode_nota = ?", (kode_nota,)
        ).fetchone()
    if not trx:
        return "Nota tidak ditemukan", 404

    # Format nomor WA ke 62...
    wa_clean = "".join(filter(str.isdigit, trx["no_wa"]))
    if wa_clean.startswith("0"):
        wa_clean = "62" + wa_clean[1:]

    pesan_wa = (
        f"*NOTA LAUNDRY - {trx['kode_nota']}*\n"
        f"Pelanggan: {trx['nama_pelanggan']}\n"
        f"Layanan: {trx['layanan']} ({trx['jumlah']} {trx['satuan']})\n"
        f"Total: Rp {trx['total_harga']:,}\n"
        f"Status Bayar: *{trx['status_bayar']}*\n"
        f"Status Cucian: *{trx['status_cucian']}*\n"
        "Terima kasih telah menggunakan jasa kami!"
    )

    return render_template(
        "nota.html", trx=trx, wa_clean=wa_clean, pesan_wa=pesan_wa
    )


if __name__ == "__main__":
    init_db()
    app.run(debug=True)