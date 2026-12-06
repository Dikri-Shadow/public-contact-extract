import unittest
from extractor import ekstrak_kontak, normalisasi_whatsapp, format_teks
class T(unittest.TestCase):
    def test_whatsapp(self):
        r=ekstrak_kontak("WhatsApp kami: 0812-3456-7890"); self.assertEqual(r[0]["nilai"],"+6281234567890")
    def test_normalisasi(self): self.assertEqual(normalisasi_whatsapp("+62 812-3456-7890"),"+6281234567890")
    def test_wa_me(self):
        r=ekstrak_kontak("chat https://wa.me/6281234567890"); self.assertEqual(r[0]["jenis"],"whatsapp")
    def test_instagram(self):
        r=ekstrak_kontak("Instagram: @contoh.kopi"); self.assertEqual(r[0]["nilai"],"@contoh.kopi")
    def test_email(self):
        r=ekstrak_kontak("Email: Halo@Contoh-Kopi.id"); self.assertEqual(r[0]["nilai"],"halo@contoh-kopi.id")
    def test_sumber_baris(self):
        r=ekstrak_kontak("baris satu\nEmail: halo@contoh-kopi.id"); self.assertEqual(r[0]["baris"],2)
    def test_tidak_ketemu(self):
        self.assertEqual(ekstrak_kontak("tidak ada kontak di sini"),[]); self.assertEqual(format_teks([]),"tidak ketemu")
    def test_dedup(self):
        r=ekstrak_kontak("@contoh.kopi https://instagram.com/contoh.kopi"); self.assertEqual(len(r),1)
if __name__=="__main__": unittest.main()
