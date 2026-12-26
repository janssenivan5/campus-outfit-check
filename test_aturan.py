import unittest

from aturan import CEK, GAGAL, LOLOS, PILIHAN, REGULER, UJIAN, periksa, saran_model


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
