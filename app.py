from pathlib import Path

import streamlit as st
from PIL import Image, ImageOps, ImageDraw

from aturan import CEK, GAGAL, LOLOS, PILIHAN, REGULER, TEKS, UJIAN, periksa, saran_model, pilih_kotak, BAWAHAN

MODEL = Path(__file__).with_name("best.pt")
ORANG = MODEL.with_name("yolo11n.pt")
st.set_page_config(page_title="Cek Outfit Kampus", page_icon="🎓", layout="wide")


@st.cache_resource
def muat_model(path, versi):
    from ultralytics import YOLO
    return YOLO(str(path))


def reset_pilihan():
    for bagian in PILIHAN:
        st.session_state[bagian] = None


def reset_foto():
    reset_pilihan()
    for kunci in ("prediksi", "orang", "terisi"):
        st.session_state.pop(kunci, None)


def deteksi(gambar):
    manusia = muat_model(ORANG, ORANG.stat().st_mtime_ns)
    pakaian = muat_model(MODEL, MODEL.stat().st_mtime_ns)
    opsi = dict(conf=0.4, imgsz=640, device="cpu", verbose=False)
    hasil = manusia.predict(gambar, classes=[0], **opsi)[0]
    orang = sorted(hasil.boxes.xyxy.int().tolist(), key=lambda b: b[0]+b[2])
    if not orang:
        return [], []

    def cari(foto, x=0, y=0):
        hasil = pakaian.predict(foto, **opsi)[0]
        daftar = []
        for a,b,c,d,skor,indeks in hasil.boxes.data.tolist():
            nama = hasil.names[int(indeks)]
            daftar.append((nama, skor, (a+x,b+y,c+x,d+y)))
        return daftar

    grup = pilih_kotak(cari(gambar), orang)
    if len(orang)>1:
        for i, area in enumerate(orang):
            if not grup[i]:
                grup[i] = pilih_kotak(cari(gambar.crop(area), *area[:2]), orang)[i]
    return orang, grup


def tampil_deteksi(gambar):
    orang, grup = st.session_state.prediksi
    if not orang:
        st.image(gambar, alt="Foto tanpa orang yang terdeteksi")
        st.warning("Perlu dicek · Orang belum terdeteksi. Ambil ulang dari leher sampai kaki.")
        return
    indeks = 0
    if len(orang)>1:
        indeks = st.selectbox("Siapa yang diperiksa?", range(len(orang)), index=None,
                              format_func=lambda i: f"Orang {i+1} dari kiri", key="orang",
                              placeholder="Pilih nomor pada foto", on_change=reset_pilihan)
    visual = gambar.copy()
    pena = ImageDraw.Draw(visual)
    for i, area in enumerate(orang):
        warna = "#00e8c1" if indeks == i else "#ffce55"
        pena.rectangle(area, outline=warna, width=4)
        pena.text(area[:2], str(i+1), font_size=max(24, gambar.width//22),
                  fill=warna, stroke_width=3, stroke_fill="black")
    kotak = grup[indeks] if indeks is not None else []
    for _, _, area in kotak:
        pena.rectangle(area, outline="#ff5186", width=5)
    st.image(visual, alt="Nomor orang dari kiri dan kotak prediksi bawahan berwarna merah muda")
    if st.session_state.get("terisi") != indeks:
        st.session_state.update(saran_model([nama for nama, _, _ in kotak]))
        st.session_state.terisi = indeks
    if indeks is None:
        st.info("Pilih satu orang untuk mengisi detail pakaian.")
    elif not kotak:
        st.warning("Perlu dicek · Bawahan belum terlihat jelas. Coba foto ulang atau isi manual.")
    else:
        st.caption("Skor model · " + " · ".join(
            f"{TEKS[BAWAHAN[nama]].split(' ·')[0]} {skor:.1%}" for nama, skor, _ in kotak))
        if len({nama for nama, _, _ in kotak})>1:
            st.warning("Perlu dicek · Prediksi bertentangan. Pilih bawahan secara manual.")
        elif kotak[0][0] == "skirt":
            st.info("Pilih panjang rok di kolom Bawahan.")
        elif kotak[0][0] == "pants":
            st.info("Konfirmasi apakah celana utuh atau jeans robek.")


def cek_foto(foto, otomatis):
    try:
        foto.seek(0)
        with Image.open(foto) as sumber:
            if sumber.width * sumber.height > 25_000_000:
                st.error("Gunakan foto berukuran maksimal 25 megapiksel.")
                return
            gambar = ImageOps.exif_transpose(sumber).convert("RGB")
    except (OSError, ValueError, Image.DecompressionBombError):
        st.error("Foto gagal dibaca. Pilih gambar JPG atau PNG lain.")
        return
    if otomatis and "prediksi" not in st.session_state:
        try:
            with st.spinner("Mendeteksi pakaian…"):
                st.session_state.prediksi = deteksi(gambar)
        except (ImportError, OSError, RuntimeError, ValueError, KeyError, AttributeError):
            st.warning("Model gagal dijalankan. Periksa instalasi Ultralytics dan best.pt. Isi manual dulu.")
    if "prediksi" in st.session_state:
        tampil_deteksi(gambar)
    else:
        st.image(gambar, alt="Foto outfit untuk diperiksa manual")


st.markdown("""
<style>
.stMainBlockContainer {max-width:1130px;padding-top:3.8rem}
.stApp {background:var(--secondary-background-color)}
[data-testid="stVerticalBlockBorderWrapper"] {background:var(--background-color);border-radius:18px}
h1,h3 {letter-spacing:-.035em}
[data-testid="stImage"] img {max-height:440px;object-fit:contain}
/* Ikuti rasio asli kamera saat pratinjau dibuka kembali. */
[data-testid="stCameraInputWebcamStyledBox"]:has(video) {height:auto}
[data-testid="stCameraInputWebcamStyledBox"] video {
    display:block;
    width:100%;
    height:auto;
    object-fit:contain;
}
</style>
""", unsafe_allow_html=True)
st.title("Cek Outfit Kampus")
lokasi = st.radio("Lokasi pemeriksaan", [REGULER, UJIAN], horizontal=True)
st.caption("Crocs dilarang saat masuk ruang ujian." if lokasi == UJIAN
           else "Crocs diperbolehkan di area umum dan kelas reguler.")

kiri, kanan = st.columns(2, gap="medium")
with kiri, st.container(border=True):
    st.subheader("Foto outfit")
    st.caption("Pastikan pakaian terlihat sampai kaki. Untuk foto grup, pilih nomor orang yang diperiksa.")
    mode = st.radio("Sumber foto", ["Ambil foto", "Unggah foto", "Tanpa foto"],
                    horizontal=True, label_visibility="collapsed", on_change=reset_foto)
    foto = None
    if mode == "Ambil foto":
        foto = st.camera_input("Kamera", resolution="720p", label_visibility="collapsed",
                               on_change=reset_foto)
    elif mode == "Unggah foto":
        foto = st.file_uploader("Pilih JPG atau PNG", type=["jpg", "jpeg", "png"],
                                on_change=reset_foto)
    if foto is not None:
        cek_foto(foto, MODEL.exists() and ORANG.exists())
    with st.expander("Lihat aturan pemeriksaan"):
        st.write("Crop top boleh dengan outer yang dipakai terbuka atau tertutup. "
                 "Atasan tanpa lengan dan kardigan transparan dilarang.")
        st.write("Jeans utuh boleh. Jeans robek, celana pendek, rok di atas lutut "
                 "dan sandal dilarang. KTM harus tergantung di leher.")
        st.caption("Prototipe berdasarkan poster dan penjelasan mahasiswa. Lokasi dipilih pengguna.")

with kanan, st.container(border=True):
    st.subheader("Detail pakaian")
    if "prediksi" in st.session_state:
        st.caption("AI menyarankan bawahan. Periksa hasilnya dan isi atasan, alas kaki serta KTM sendiri.")
    else:
        st.caption("Mode manual · Pilih kondisi yang terlihat. Kamu bisa mencoba tanpa foto.")
    daftar_orang, _ = st.session_state.get("prediksi", ([], []))
    tunggu = len(daftar_orang) > 1 and st.session_state.get("orang") is None
    pilihan = {}
    for bagian, opsi in PILIHAN.items():
        pilihan[bagian] = st.selectbox(bagian, opsi + ["ragu"], index=None,
                                       placeholder="Pilih kondisi", format_func=TEKS.get, key=bagian, disabled=tunggu)
    if "prediksi" not in st.session_state:
        st.button("Kosongkan pilihan", on_click=reset_pilihan)

status, rincian = periksa(lokasi, pilihan)
with st.container(border=True):
    st.subheader("Hasil pemeriksaan")
    if tunggu:
        st.info("Pilih nomor orang pada foto terlebih dahulu.")
    elif not any(pilihan.values()) and "prediksi" in st.session_state:
        st.warning(CEK + " · Lengkapi detail pakaian untuk melanjutkan.")
    elif not any(pilihan.values()):
        st.info("Pilih kondisi pakaian untuk melihat hasil pemeriksaan.")
    else:
        tampil = {LOLOS: st.success, CEK: st.warning, GAGAL: st.error}
        tampil[status](f"**{status}** · {lokasi}")
        for bagian, (nilai, alasan) in rincian.items():
            st.write(f"**{bagian} · {nilai}** — {alasan}")
        st.caption("Hasil berdasarkan pilihan di formulir. Pemeriksaan kartu hanya menilai cara pemakaian.")
