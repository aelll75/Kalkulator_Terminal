PERINTAH_KELUAR = {"close", "keluar", "quit"}
PERINTAH_BERSIH = {"clear", "reset"}
OPERATOR_LANJUTAN = {"+", "*", "/", "%"}

def bersihkan_teks(teks: str) -> str:
    """Membersihkan spasi berlebih dan mengubah koma desimal menjadi titik."""
    return " ".join(teks.strip().replace(",", ".").split())


def baca_input_terminal(hasil_sebelumnya: float | None = None) -> dict:
    """Membaca input dari terminal dan mengembalikan dictionary berstatus jelas."""
    mentah = input("\nEXPRESSION INPUT\n> ")
    bersih = bersihkan_teks(mentah)

    if not bersih:
        return {"jenis": "kosong", "nilai": "", "lanjutan": False}

    kecil = bersih.lower()
    if kecil in PERINTAH_KELUAR:
        return {"jenis": "perintah", "nilai": "keluar", "lanjutan": False}
    if kecil in PERINTAH_RIWAYAT:
        return {"jenis": "perintah", "nilai": "riwayat", "lanjutan": False}
    if kecil in PERINTAH_BERSIH:
        return {"jenis": "perintah", "nilai": "bersih", "lanjutan": False}

    lanjutan = False
    if bersih[0] in OPERATOR_LANJUTAN and hasil_sebelumnya is not None:
        bersih = f"{hasil_sebelumnya:g} {bersih}"
        lanjutan = True

    return {"jenis": "ekspresi", "nilai": bersih, "lanjutan": lanjutan}
