import unittest

from aturan import CEK, GAGAL, LOLOS, PILIHAN, REGULER, UJIAN, periksa, saran_model, pilih_kotak


class UjiAturan(unittest.TestCase):
    def setUp(self):
        self.dasar = {bagian: opsi[0] for bagian, opsi in PILIHAN.items()}

    def test_lokasi_dan_outer(self):
        for lokasi in [REGULER, UJIAN]:
            for atasan in ["kaos", "crop_top", "crop_tertutup", "crop_terbuka"]:
                for kaki in ["sepatu", "crocs", "sandal"]:
                    pilihan = {**self.dasar, "Atasan": atasan, "Alas kaki": kaki}
                    gagal = atasan == "crop_top" or kaki == "sandal" or (
                        kaki == "crocs" and lokasi == UJIAN
                    )
                    self.assertEqual(periksa(lokasi, pilihan)[0], GAGAL if gagal else LOLOS)

    def test_bawahan(self):
        for nilai in PILIHAN["Bawahan"]:
            status, _ = periksa(REGULER, {**self.dasar, "Bawahan": nilai})
            if nilai in ("panjang_cek", "rok_cek"):
                self.assertEqual(status, CEK)
            else:
                self.assertEqual(status, LOLOS if nilai in ("celana_panjang", "rok_panjang") else GAGAL)

    def test_ktm_dan_foto_tidak_lengkap(self):
        self.assertEqual(periksa(REGULER, {})[0], CEK)
        for nilai, status in [("tali", CEK), ("tanpa_ktm", GAGAL), ("ragu", CEK)]:
            self.assertEqual(periksa(REGULER, {**self.dasar, "KTM": nilai})[0], status)
        status, rincian = periksa(UJIAN, {"Alas kaki": "crocs"})
        self.assertEqual(status, GAGAL)
        self.assertEqual(rincian["KTM"][0], CEK)

    def test_deteksi_ambigu(self):
        self.assertEqual(saran_model(["crop_top", "outer", "sepatu", "crocs"]), {"Atasan": "crop_ragu"})
        self.assertEqual(saran_model([]), {})
        self.assertEqual(saran_model(list(self.dasar.values())), self.dasar)

    def test_saran_bawahan(self):
        self.assertEqual(saran_model(["shorts"]), {"Bawahan": "celana_pendek"})
        self.assertEqual(saran_model(["shorts", "skirt"]), {})
        for nama in ("pants", "skirt"):
            status, detail = periksa(REGULER, {**self.dasar, **saran_model([nama])})
            self.assertEqual(status, CEK)
            self.assertEqual(detail["Bawahan"][0], CEK)

    def test_grup(self):
        orang = [(0, 0, 60, 100), (50, 0, 100, 100)]
        kiri = ("skirt", 0.8, (5, 50, 45, 80))
        kanan = ("pants", 0.9, (66, 50, 98, 95))
        ambigu = ("shorts", 0.5, (45, 50, 65, 75))
        self.assertEqual(pilih_kotak([kanan, ambigu, kiri], orang), [[kiri], [kanan]])
