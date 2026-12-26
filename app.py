from pathlib import Path

import streamlit as st
from PIL import Image, ImageOps

from aturan import CEK, GAGAL, LOLOS, PILIHAN, REGULER, TEKS, UJIAN, periksa, saran_model

MODEL = Path(__file__).with_name("best.pt")
st.set_page_config(page_title="Cek Outfit Kampus", page_icon="🎓", layout="wide")


@st.cache_resource
def muat_model(versi):
    from ultralytics import YOLO
    return YOLO(str(MODEL))


def reset_pilihan():
    for bagian in PILIHAN:
        st.session_state[bagian] = None
    st.session_state.pop("prediksi", None)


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
    gambar.thumbnail((1280, 1280))
    if otomatis and "prediksi" not in st.session_state:
        try:
            with st.spinner("Mendeteksi pakaian…"):
                model = muat_model(MODEL.stat().st_mtime_ns)
                hasil = model.predict(gambar, conf=0.4, device="cpu", verbose=False)[0]
                label = [hasil.names[int(k.cls.item())] for k in hasil.boxes]
                st.session_state.prediksi = (hasil.plot(), label)
                st.session_state.update(saran_model(label))
        except (ImportError, OSError, RuntimeError, ValueError, KeyError, AttributeError):
            st.warning("Model gagal dijalankan. Periksa instalasi Ultralytics dan best.pt. Isi manual dulu.")
    if "prediksi" in st.session_state:
        visual, label = st.session_state.prediksi
        st.image(visual, channels="BGR")
        st.caption("Deteksi: " + (", ".join(label) or "belum ada objek yang dikenali"))
    else:
        st.image(gambar)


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
    st.caption("Satu orang, dari leher sampai kaki. Tutupi data pribadi pada KTM.")
    mode = st.radio("Sumber foto", ["Ambil foto", "Unggah foto", "Tanpa foto"],
                    horizontal=True, label_visibility="collapsed", on_change=reset_pilihan)
    foto = None
    if mode == "Ambil foto":
        foto = st.camera_input("Kamera", resolution="720p", label_visibility="collapsed",
                               on_change=reset_pilihan)
    elif mode == "Unggah foto":
        foto = st.file_uploader("Pilih JPG atau PNG", type=["jpg", "jpeg", "png"],
                                on_change=reset_pilihan)
    if foto is not None:
        cek_foto(foto, MODEL.exists())
    with st.expander("Lihat aturan pemeriksaan"):
        st.write("Crop top boleh dengan outer yang dipakai terbuka atau tertutup. "
                 "Atasan tanpa lengan dan kardigan transparan dilarang.")
        st.write("Jeans utuh boleh. Jeans robek, celana pendek, rok di atas lutut "
                 "dan sandal dilarang. KTM harus tergantung di leher.")
        st.caption("Prototipe berdasarkan poster dan penjelasan mahasiswa. Lokasi dipilih pengguna.")

with kanan, st.container(border=True):
    st.subheader("Detail pakaian")
    if "prediksi" in st.session_state:
        st.caption("Periksa saran model. Konfirmasi sendiri apakah outer dipakai dan kartu adalah KTM.")
    else:
        st.caption("Mode manual · Pilih kondisi yang terlihat. Kamu bisa mencoba tanpa foto.")
    pilihan = {}
    for bagian, opsi in PILIHAN.items():
        pilihan[bagian] = st.selectbox(bagian, opsi + ["ragu"], index=None,
                                       placeholder="Pilih kondisi", format_func=TEKS.get, key=bagian)
    if "prediksi" not in st.session_state:
        st.button("Kosongkan pilihan", on_click=reset_pilihan)

status, rincian = periksa(lokasi, pilihan)
with st.container(border=True):
    st.subheader("Hasil pemeriksaan")
    if not any(pilihan.values()):
        st.info("Pilih kondisi pakaian untuk melihat hasil pemeriksaan.")
    else:
        tampil = {LOLOS: st.success, CEK: st.warning, GAGAL: st.error}
        tampil[status](f"**{status}** · {lokasi}")
        for bagian, (nilai, alasan) in rincian.items():
            st.write(f"**{bagian} · {nilai}** — {alasan}")
        st.caption("Hasil berdasarkan pilihan di formulir. Pemeriksaan kartu hanya menilai cara pemakaian.")
