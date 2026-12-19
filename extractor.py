#!/usr/bin/env python3
"""Ekstrak kontak publik dari teks atau file HTML contoh.

Hanya mengambil kontak yang tertulis di teks halaman:
nomor WhatsApp, Instagram, dan email.
Tiap kontak wajib membawa penanda sumber: nomor baris
tempat kontak itu ditemukan. Tidak mengarang kontak.
Tanpa dependensi di luar pustaka standar Python.
Penggunaan:
  python3 extractor.py contoh.html
  python3 extractor.py contoh.html --json
"""
import argparse
import html
import json
import re
import sys
from pathlib import Path

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
IG_URL_RE = re.compile(r"instagram\.com/([A-Za-z0-9._]+)", re.IGNORECASE)
IG_HANDLE_RE = re.compile(r"(?<![A-Za-z0-9._@])@([A-Za-z0-9._]{2,30})")
# Nomor seluler Indonesia: 08 diikuti 8-11 digit, atau +62 8 diikuti
# 7-10 digit. Batas (?<!\d) dan (?!\d) mencegah nomor order panjang
# atau angka sesudah nomor (mis. tahun) ikut tertelan jadi WhatsApp.
WA_ME_RE = re.compile(r"wa\.me/((?:\+?62|0)8\d{8,11})(?!\d)", re.IGNORECASE)
WA_PHONE_RE = re.compile(r"phone=((?:\+?62|0)8\d{8,11})(?!\d)", re.IGNORECASE)
WA_NUMBER_RE = re.compile(
    r"(?<!\d)((?:\(\+62\)|\+62)[ \-]?8(?:[ \-]?\d){7,10}"
    r"|08(?:[ \-]?\d){8,11})(?!\d)")


def strip_tags(line):
    plain = re.sub(r"<[^>]+>", " ", line)
    return html.unescape(plain)


def normalisasi_whatsapp(raw):
    angka = re.sub(r"\D", "", raw)
    if angka.startswith("08"):
        return "+62" + angka[1:]
    if angka.startswith("62"):
        return "+62" + angka[2:]
    if raw.strip().startswith("+62"):
        return "+62" + angka[2:]
    return "+" + angka


def _tambah(daftar, terlihat, jenis, nilai, baris, sumber):
    kunci = (jenis, nilai.lower())
    if kunci in terlihat:
        return
    terlihat.add(kunci)
    daftar.append({
        "jenis": jenis,
        "nilai": nilai,
        "baris": baris,
        "sumber": sumber[:120],
    })


def ekstrak_kontak(teks):
    """Kembalikan daftar kontak terstruktur dari teks.

    Tiap item: jenis, nilai, baris, sumber.
    Daftar kosong berarti tidak ketemu, bukan dibuat-buat.
    """
    daftar = []
    terlihat = set()
    for nomor_baris, baris_asli in enumerate(teks.splitlines(), start=1):
        polos = strip_tags(baris_asli)
        cari = baris_asli + " " + polos
        sumber = polos.strip()
        if not sumber:
            sumber = baris_asli.strip()
        for cocok in WA_ME_RE.findall(cari):
            _tambah(daftar, terlihat, "whatsapp",
                    normalisasi_whatsapp(cocok), nomor_baris, sumber)
        for cocok in WA_PHONE_RE.findall(cari):
            _tambah(daftar, terlihat, "whatsapp",
                    normalisasi_whatsapp(cocok), nomor_baris, sumber)
        for cocok in WA_NUMBER_RE.findall(cari):
            _tambah(daftar, terlihat, "whatsapp",
                    normalisasi_whatsapp(cocok), nomor_baris, sumber)
        for cocok in IG_URL_RE.findall(cari):
            nama = cocok.strip("._")
            if nama:
                _tambah(daftar, terlihat, "instagram",
                        "@" + nama, nomor_baris, sumber)
        for cocok in IG_HANDLE_RE.findall(polos):
            nama = cocok.strip("._")
            if nama:
                _tambah(daftar, terlihat, "instagram",
                        "@" + nama, nomor_baris, sumber)
        for cocok in EMAIL_RE.findall(polos):
            _tambah(daftar, terlihat, "email",
                    cocok.lower(), nomor_baris, sumber)
    return daftar


def ekstrak_dari_file(lokasi):
    teks = Path(lokasi).read_text(encoding="utf-8", errors="ignore")
    return ekstrak_kontak(teks)


def format_teks(daftar):
    if not daftar:
        return "tidak ketemu"
    baris = []
    for item in daftar:
        baris.append(
            f"{item['jenis']}: {item['nilai']} "
            f"(baris {item['baris']}: {item['sumber']})"
        )
    return "\n".join(baris)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Ekstrak kontak publik dari teks atau HTML.")
    parser.add_argument("masukan", help="file teks atau HTML")
    parser.add_argument("--json", action="store_true",
                        help="keluaran JSON")
    args = parser.parse_args(argv)
    try:
        daftar = ekstrak_dari_file(args.masukan)
    except FileNotFoundError:
        print(f"file tidak ketemu: {args.masukan}", file=sys.stderr)
        return 2
    except OSError as err:
        print(f"gagal membaca file: {err}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(daftar, indent=2, ensure_ascii=True))
    else:
        print(format_teks(daftar))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
