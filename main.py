"""Satu baris ulasan hotel dari sudut pandang kucing, untuk @wantorieta15.

Program kecil ini hanya merangkai satu kalimat ulasan bintang satu lalu
menyimpannya sebagai entry.txt. Tidak ada jaringan, tidak ada dependensi
di luar pustaka standar Python.
"""

import os
import sys

# Nama berkas keluaran dan direktori bawaan bila variabel lingkungan
# MAKEFUN_OUTPUT_DIR tidak diisi oleh harness penilai.
OUTPUT_FILENAME = "entry.txt"
FALLBACK_OUTPUT_DIR = "/output"
PUBLISHED_FILE_MODE = 0o644

# Ulasan dirakit dari tiga potongan supaya maksud tiap bagian terbaca:
# nilai bintang, keluhan biaya tambahan, lalu pembalikan nasib di kamar.
_OPENING = "One star: "
_COMPLAINT = "they charged me extra for bringing my emotional support human"
_PUNCHLINE = " \u2014 then he got the good bed and I got the floor."


def _compose_review():
    """Gabungkan potongan-potongan ulasan menjadi satu kalimat utuh."""
    pieces = [_OPENING, _COMPLAINT, _PUNCHLINE]
    assembled = ""
    for piece in pieces:
        assembled += piece
    return assembled


def _resolve_output_dir():
    """Tentukan direktori keluaran dari lingkungan, atau pakai bawaan."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    return FALLBACK_OUTPUT_DIR


def _publish_review(directory, review):
    """Tulis ulasan ke entry.txt di dalam direktori yang diminta."""
    if not os.path.isdir(directory):
        os.makedirs(directory, exist_ok=True)
    destination = os.path.join(directory, OUTPUT_FILENAME)
    handle = open(destination, "w", encoding="utf-8")
    try:
        handle.write(review)
    finally:
        handle.close()
    os.chmod(destination, PUBLISHED_FILE_MODE)
    return destination


def _run():
    """Rangkai ulasan, tentukan tujuan, lalu publikasikan dan laporkan."""
    review = _compose_review()
    directory = _resolve_output_dir()
    destination = _publish_review(directory, review)
    print("Wrote entry to {0}".format(destination))
    return 0


if __name__ == "__main__":
    sys.exit(_run())
