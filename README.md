# Ekstrak Kontak Publik

Kontak publik yang tertulis di teks halaman usaha dikumpulkan jadi daftar terstruktur: WhatsApp, Instagram, dan email. Tiap kontak membawa penanda sumber berupa nomor baris tempat kontak ditemukan, supaya bisa dicek ulang. Kontak yang tidak tertulis dinyatakan tidak ketemu, tidak dibuat-buat.

Hanya pustaka standar Python 3, tanpa dependensi.

## Pakai

```bash
python3 extractor.py contoh.html
python3 extractor.py contoh.html --json
python3 -m unittest -v
```

`contoh.html` berisi data fiktif berlabel contoh.

## Batas dan pemakaian bertanggung jawab

Alat ini hanya membaca file teks atau HTML lokal. Tidak mengambil halaman dari internet dan tidak menjalankan JavaScript. Normalisasi WhatsApp memakai aturan Indonesia +62 dan 08, termasuk format `(+62) 812-...`. Hanya nomor seluler berawalan 08 atau +62 8 dengan panjang wajar yang diterima, jadi nomor order panjang, telepon rumah, dan angka sesudah nomor (mis. tahun) tidak ikut terbaca sebagai WhatsApp.

Gunakan hanya untuk kontak yang memang dipublikasikan pemilik usaha untuk dihubungi, hormati penolakan, dan jangan dipakai untuk spam atau pengumpulan data pribadi massal.

Dikembangkan bersama tim agen pemilik. Lisensi MIT.
