# Cek Outfit Kampus

## Deteksi bawahan otomatis

Letakkan best.pt dari latihan tiga kelas dan yolo11n.pt pendeteksi orang di samping app.py. Keduanya tersedia lokal di laptop proyek dan diabaikan Git. Di komputer baru, pasang dependensi dengan python -m pip install -r requirements.txt dan sediakan kedua model sebelum menjalankan jalankan.cmd. Tanpa berkas model, formulir berjalan manual.

Pilih Ambil foto atau Unggah foto. Pada foto grup, pilih nomor dari kiri. Kotak merah muda menunjukkan prediksi bawahan. Konfirmasi panjang rok dan kondisi jeans. Periksa saran sebelum menggunakan hasil. Jika deteksi bertentangan atau kosong, pilih secara manual. Model dilatih untuk pants, shorts dan skirt saja.

## Progres proyek — 26 Desember 2026

**Posisi terakhir:** web lokal mendeteksi tiga jenis bawahan. Detail lain diisi manual.

### Selesai

- [x] Buka proyek di VS Code, hubungkan Git ke GitHub, dan push versi awal ke main.
- [x] Buat web Streamlit dengan kamera, unggah foto, dan mode tanpa foto.
- [x] Terapkan aturan atasan, bawahan, alas kaki, dan KTM. Crocs hanya dilarang saat masuk ruang ujian. Crop top boleh dengan outer terbuka maupun tertutup.
- [x] Tampilkan hasil Sesuai, Tidak sesuai, atau Perlu dicek beserta alasan per bagian.
- [x] Kosongkan pilihan dan hasil saat foto diganti, dihapus, atau mode berubah. Lokasi tetap tersimpan.
- [x] Perbaiki pratinjau kamera dan peluncur lokal di http://127.0.0.1:8502. Pengguna sudah mengonfirmasi tampilan kamera setelah pindah mode.
- [x] Jalankan empat tes aturan dan uji pergantian input dengan foto simulasi.
- [x] Siapkan notebook Colab dan rancangan 15 kelas deteksi.

### Checkpoint setelah eksperimen rok versi 5

- Model web aktif memakai best.pt tiga kelas (pants, shorts, skirt) dan yolo11n.pt untuk orang. Pengguna sudah menguji skenario kamera, unggah, grup dan aturan. Enam tes aturan lulus. Konfirmasi panjang rok tetap manual.
- Latihan_Kaggle.ipynb untuk 2 kelas, Latihan_3_Kelas.ipynb untuk 3 kelas, Uji_Foto_Baru.ipynb untuk prediksi.
- Eksperimen_Rok_28_v5.ipynb memakai Rok_Gabungan_28_v5.zip. Ada 10 foto koleksi pengguna (asal per foto masih perlu konfirmasi) dan 18 foto sekunder Kaggle. Empat koreksi ke rok_pendek pada ID 11317, 24862, 2560, 16379. Pengguna menyetujui 8 tambahan rok panjang. Data latih 12 per kelas dan validasi 2 per kelas.
- YOLO11n 80 epoch, 320 piksel, batch 2. Pada skor minimal 0,4 dan IoU minimal 0,5, versi 5 cocok pada 24/24 latih. Di validasi satu foto benar tanpa konflik, satu mendapat dua kelas berlawanan, dua terlewat. Versi 4 satu benar dan tiga terlewat. Belum ada tes independen. Bobot eksperimen dua kelas di Hasil_Training_Rok_28_v5.zip tidak boleh menimpa best.pt web.
- Berikutnya: periksa Perbandingan_Validasi_v4_v5.png (kaggle_5809 dan kaggle_6695 terlewat, rok_panjang_01 konflik), tambah variasi sekitar lutut, siapkan tes terpisah berdasarkan orang. Konfirmasi sumber dan izin. Lanjutkan kategori lain, evaluasi, deploy, dan laporan.
- Simpan ZIP, model dan foto di penyimpanan privat. Git menyimpan kode dan notebook tanpa output foto. Bila pindah perangkat, pulihkan file privat secara terpisah.

Di Windows, klik dua kali jalankan.cmd. Biarkan terminal terbuka selama memakai web. Tekan Ctrl+C di terminal untuk berhenti. Jika browser belum terbuka, salin alamat lokal yang muncul di terminal. Kamera membutuhkan izin browser. Untuk mencoba tanpa kamera, pilih Unggah foto atau Tanpa foto.

## Instalasi di komputer baru

Dari terminal folder proyek, gunakan lingkungan Python khusus proyek.

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install streamlit Pillow
    .\.venv\Scripts\python.exe -m streamlit run app.py

Untuk menjalankan deteksi, pasang juga Ultralytics di lingkungan yang sama dan letakkan best.pt hasil latihan sendiri di samping app.py. requirements.txt mencakup seluruh dependensi termasuk model. Tanpa model, foto menjadi referensi untuk pilihan manual. demo.html adalah simulasi lama yang hanya memeriksa dua bagian.

## Coba pemeriksaan manual

Pilih kelas reguler, crop top dengan outer terbuka, jeans utuh, Crocs, dan kartu tergantung. Hasilnya sesuai. Ubah lokasi ke ruang ujian dan perhatikan alasan di alas kaki. Kembali ke kelas reguler, lalu pilih hanya tali terlihat. Hasilnya perlu dicek. Mengganti foto mengosongkan pilihan.

Aturan prototipe mengikuti poster dan keterangan mahasiswa. Outer terbuka maupun tertutup boleh dipakai bersama crop top. Crocs hanya dilarang saat masuk ruang ujian. Web mengandalkan lokasi pilihan pengguna. Atribut yang kurang jelas memerlukan pemeriksaan manual. Pelanggaran yang diketahui tetap muncul meskipun ada bagian lain yang kurang jelas.

## Data dan training

Gunakan foto satu orang dengan izin. Simpan data di luar repo. Pakai kartu tiruan tanpa informasi pribadi. Pisahkan orang di kelompok latih, validasi, dan uji sebelum menggabungkan sumber primer dan sekunder. Periksa lisensi dan samakan anotasi antar sumber.

Urutan ID mulai dari nol di Latihan_Outfit.ipynb sama dengan LABEL di aturan.py. Anotasi outer yang dipakai dengan satu label outer, baik tertutup maupun terbuka. Tandai crop_top hanya ketika terlihat. Untuk bawahan, pilih satu kelas per objek. Gunakan rok_pendek untuk rok di atas lutut. Gunakan ktm_gantung pada kartu yang terlihat menggantung di leher. Tali saja tidak diberi kotak kartu.

Jalankan notebook di Colab. Bagian pertama memakai model umum. Training memerlukan dataset beranotasi dengan semua kelas di setiap pembagian. Web memberi saran jika satu kategori terdeteksi per bagian. Pengguna perlu mengonfirmasi outer dan memeriksa kartu secara manual. Model belum dilatih untuk proyek ini.

Jalankan tes dari folder proyek dengan `python -m unittest discover`. Git hanya melacak nama yang diizinkan di .gitignore.
