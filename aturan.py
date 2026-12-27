REGULER = "Area umum / kelas reguler"
UJIAN = "Masuk ruang ujian"
LOLOS = "Sesuai"
GAGAL = "Tidak sesuai"
CEK = "Perlu dicek"

# Urutan kelas mengikuti notebook Colab. Kondisi yang tidak terlihat
# ditangani oleh formulir, bukan sebagai objek yang diberi kotak.
LABEL = {
    "kaos": "Kaos berlengan",
    "kemeja": "Kemeja",
    "celana_panjang": "Celana panjang / jeans utuh",
    "celana_pendek": "Celana pendek",
    "crop_top": "Crop top",
    "outer": "Outer",
    "tanpa_lengan": "Atasan tanpa lengan",
    "kardigan_transparan": "Kardigan transparan",
    "jeans_robek": "Jeans robek",
    "rok_pendek": "Rok di atas lutut",
    "rok_panjang": "Rok selutut atau lebih panjang",
    "sepatu": "Sepatu tertutup",
    "crocs": "Crocs",
    "sandal": "Sandal / sandal jepit",
    "ktm_gantung": "Kartu tergantung di leher",
}

PILIHAN = {
    "Atasan": ["kaos", "kemeja", "crop_top", "crop_terbuka", "crop_tertutup",
               "crop_ragu", "tanpa_lengan", "kardigan_transparan"],
    "Bawahan": ["celana_panjang", "jeans_robek", "celana_pendek", "rok_pendek", "rok_panjang",
                "panjang_cek", "rok_cek"],
    "Alas kaki": ["sepatu", "crocs", "sandal"],
    "KTM": ["ktm_gantung", "tali", "tanpa_ktm"],
}
TEKS = {
    **LABEL,
    "panjang_cek": "Celana panjang · cek kondisi jeans",
    "rok_cek": "Rok · cek panjang",
    "crop_top": "Crop top tanpa outer",
    "crop_terbuka": "Crop top + outer terbuka",
    "crop_tertutup": "Crop top + outer tertutup",
    "crop_ragu": "Crop top · outer kurang jelas",
    "tali": "Hanya tali terlihat / kartu tertutup",
    "tanpa_ktm": "Tidak memakai KTM di leher",
    "ragu": "Tidak terlihat jelas / lainnya",
}
PELANGGARAN = {
    "crop_top": "Kenakan outer bersama crop top. Outer boleh terbuka.",
    "tanpa_lengan": "Pilih atasan berlengan.",
    "kardigan_transparan": "Ganti kardigan transparan dengan bahan yang tidak menerawang.",
    "jeans_robek": "Gunakan jeans utuh atau celana panjang lain.",
    "celana_pendek": "Ganti celana pendek dengan celana panjang.",
    "rok_pendek": "Gunakan rok minimal selutut.",
    "sandal": "Ganti sandal dengan sepatu.",
    "tanpa_ktm": "Kenakan KTM dengan tali di leher.",
}


def periksa(lokasi, pilihan):
    rincian = {}
    for bagian, opsi in PILIHAN.items():
        nilai = pilihan.get(bagian)
        if nilai == "rok_cek":
            rincian[bagian] = (CEK, "Pilih panjang rok berdasarkan posisi ujung rok terhadap lutut.")
        elif nilai == "panjang_cek":
            rincian[bagian] = (CEK, "Konfirmasi celana panjang utuh atau jeans robek.")
        elif nilai not in opsi:
            rincian[bagian] = (CEK, f"Pastikan {bagian.lower()} terlihat jelas.")
        elif nilai == "crocs" and lokasi == UJIAN:
            rincian[bagian] = (GAGAL, "Ganti Crocs dengan sepatu sebelum masuk ruang ujian.")
        elif nilai in PELANGGARAN:
            rincian[bagian] = (GAGAL, PELANGGARAN[nilai])
        elif nilai == "tali":
            rincian[bagian] = (CEK, "Perlihatkan kartu yang tergantung di leher.")
        elif nilai == "crop_ragu":
            rincian[bagian] = (CEK, "Pastikan outer terlihat sedang dipakai.")
        else:
            rincian[bagian] = (LOLOS, TEKS[nilai])
    status = {hasil for hasil, alasan in rincian.values()}
    return (GAGAL if GAGAL in status else CEK if CEK in status else LOLOS), rincian


def saran_model(label):
    if len(set(label)) > 1 and set(label).intersection({"pants", "shorts", "skirt"}):
        return {}
    if label and label[0] in BAWAHAN:
        return {"Bawahan": BAWAHAN[label[0]]}
    # Tidak terdeteksi belum tentu tidak dipakai. Konfirmasi outer secara manual.
    saran = {}
    for bagian, opsi in PILIHAN.items():
        cocok = set(opsi).intersection(label)
        if len(cocok) == 1:
            nilai = cocok.pop()
            saran[bagian] = "crop_ragu" if nilai == "crop_top" else nilai
    return saran


BAWAHAN = {"pants": "panjang_cek", "shorts": "celana_pendek", "skirt": "rok_cek"}


def pilih_kotak(deteksi, orang):
    # Kotak yang berada di dua orang sekaligus harus diperiksa manual.
    hasil = [[] for _ in orang]
    for nama, skor, (a, b, c, d) in deteksi:
        x, y = (a+c)/2, (b+d)/2
        cocok = [i for i, (kiri, atas, kanan, bawah) in enumerate(orang)
                 if kiri <= x <= kanan and atas <= y <= bawah]
        if len(cocok) == 1:
            hasil[cocok[0]].append((nama, skor, (a,b,c,d)))
    return hasil
