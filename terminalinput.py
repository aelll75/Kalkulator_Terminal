# Semua kata perintah dalam satu dictionary.
# Kiri = kata yang boleh diketik user, kanan = perintah baku yang dikirim ke main.py
PERINTAH = {
    "close": "keluar", "keluar": "keluar", "quit": "keluar",
    "history": "riwayat", "riwayat": "riwayat",
    "clear": "bersih", "reset": "bersih",
}

# Operator yang boleh dipakai di awal ketikan buat nyambung hasil sebelumnya
OPERATOR_LANJUTAN = {"+", "-", "*", "/", "%", "^", "//"}


def bersihkan_teks(teks: str) -> str:
    # Buang spasi pinggir, koma jadi titik, spasi ganda jadi satu
    return " ".join(teks.strip().replace(",", ".").split())


def format_angka(angka: float) -> str:
    # Angka ditulis 10 digit di belakang titik biar sisa kotoran float nggak ikut,
    # terus nol dan titik di ujung kanan dibuang (15.0 jadi 15)
    teks = f"{angka:.16f}".rstrip("0").rstrip(".")
    # Kalau hasilnya kosong atau "-0", diganti jadi "0" biar tampilannya rapi
    return teks if teks not in ("", "-0") else "0"


def baca_input_terminal(hasil_sebelumnya: float | None = None) -> dict:
    # Baca ketikan user, lalu rapikan lewat bersihkan_teks
    mentah = input("\nEXPRESSION INPUT\n> ")
    bersih = bersihkan_teks(mentah)

    # Kalau user cuma tekan Enter, balikin jenis "kosong"
    if not bersih:
        return {"jenis": "kosong", "nilai": "", "lanjutan": False}

    # Huruf kecil cuma buat ngecek perintah (KELUAR sama dengan keluar)
    kecil = bersih.lower()

    # Kalau ketikannya ada di dictionary PERINTAH, ambil perintah bakunya.
    # Contoh: PERINTAH["quit"] hasilnya "keluar"
    if kecil in PERINTAH:
        return {"jenis": "perintah", "nilai": PERINTAH[kecil], "lanjutan": False}

    # Awalnya anggap ekspresi berdiri sendiri, nggak nyambung hasil sebelumnya
    lanjutan = False

    # Cek apakah ketikan diawali salah satu operator di set
    diawali_operator = bersih.startswith(tuple(OPERATOR_LANJUTAN))

    # Khusus "-": kalau nggak diikuti spasi ("-15"), itu angka negatif, bukan operator.
    # Kalau ada spasi ("- 3"), baru dianggap pengurangan dari hasil sebelumnya
    if bersih[0] == "-" and not bersih.startswith("- "):
        diawali_operator = False

    # Kalau diawali operator dan sudah ada hasil sebelumnya, hasil itu ditempel di depan.
    # Contoh: hasil sebelumnya 15, ketik "* 2" jadi "15 * 2"
    if diawali_operator and hasil_sebelumnya is not None:
        bersih = f"{format_angka(hasil_sebelumnya)} {bersih}"
        lanjutan = True

    # Bukan kosong dan bukan perintah, berarti ekspresi matematika
    return {"jenis": "ekspresi", "nilai": bersih, "lanjutan": lanjutan}


if __name__ == "__main__":
    hasil = baca_input_terminal(hasil_sebelumnya=15)
    print(hasil)
