import streamlit as st
from pathlib import Path
from PIL import Image, ImageOps, UnidentifiedImageError
from ultralytics import YOLO

st.title("Pemeriksa pakaian kampus")
st.caption("Foto satu orang dengan atasan dan bawahan terlihat jelas.")
mode = st.radio("Sumber foto", ["Ambil Foto", "Unggah Foto"], horizontal=True)
if mode == "Ambil Foto":
    foto = st.camera_input("Ambil foto pakaian")
else:
    foto = st.file_uploader("Pilih foto", type=["jpg", "jpeg", "png"])

@st.cache_resource
def muat_model():
    return YOLO(str(Path(__file__).with_name("best.pt")))

if foto:
    try:
        gambar = ImageOps.exif_transpose(Image.open(foto)).convert("RGB")
    except (UnidentifiedImageError, OSError):
        st.error("Foto gagal dibaca. Coba foto lain.")
        st.stop()
    if not Path(__file__).with_name("best.pt").exists():
        st.image(gambar)
        st.info("Pratinjau saja. Letakkan best.pt dari Colab di folder app.py untuk menjalankan deteksi.")
        st.stop()
    hasil = muat_model().predict(gambar, conf=0.4, device="cpu")[0]
    st.image(hasil.plot(), channels="BGR")
    if not len(hasil.boxes):
        st.warning("Pakaian belum terdeteksi. Coba foto lagi dengan pencahayaan yang lebih baik.")
    for kotak in hasil.boxes:
        st.write(f"{hasil.names[int(kotak.cls.item())]} • skor model {kotak.conf.item():.0%}")
    st.caption("Penilaian kesesuaian menunggu pedoman resmi kampus.")

