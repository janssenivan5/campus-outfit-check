# Cek Outfit Kampus

## Progres proyek — 26 Desember 2026

**Posisi terakhir:** web lokal siap untuk pemeriksaan manual. Model khusus pakaian kampus belum dilatih. Mulai sesi berikutnya dari persiapan dataset.

### Selesai

- [x] Buka proyek di VS Code, hubungkan Git ke GitHub, dan push versi awal ke main.
- [x] Buat web Streamlit dengan kamera, unggah foto, dan mode tanpa foto.
- [x] Terapkan aturan atasan, bawahan, alas kaki, dan KTM. Crocs hanya dilarang saat masuk ruang ujian. Crop top boleh dengan outer terbuka maupun tertutup.
- [x] Tampilkan hasil Sesuai, Tidak sesuai, atau Perlu dicek beserta alasan per bagian.
- [x] Kosongkan pilihan dan hasil saat foto diganti, dihapus, atau mode berubah. Lokasi tetap tersimpan.
- [x] Perbaiki pratinjau kamera dan peluncur lokal di http://127.0.0.1:8502. Pengguna sudah mengonfirmasi tampilan kamera setelah pindah mode.
- [x] Jalankan empat tes aturan dan uji pergantian input dengan foto simulasi.
- [x] Siapkan notebook Colab dan rancangan 15 kelas deteksi.

### Sesi berikutnya — persiapan training

- [ ] Buka Latihan_Outfit.ipynb di Colab. Jalankan sampai langkah 2 dengan satu foto untuk mengecek prediksi model umum.
- [ ] Tinjau 15 kelas di langkah 3 bersama aturan.py. Tentukan contoh setiap kelas sebelum memberi label. Konfirmasi cara menilai KTM yang tertutup.
- [ ] Kumpulkan contoh foto primer dan periksa lisensi serta label dataset sekunder dari Kaggle.
- [ ] Coba anotasi beberapa foto. Periksa kotak dan ID kelas sebelum melanjutkan ke seluruh dataset.
- [ ] Pisahkan orang antara data latih, validasi, dan uji. Periksa kelengkapan kelas dan ekspor dataset.zip dalam format YOLO.
- [ ] Jalankan training singkat di Colab. Periksa hasil validasi dan simpan best.pt.

### Setelah training

- [ ] Uji model pada data uji terpisah dan catat hasil per kelas serta kesalahan keputusan aturan.
- [ ] Hubungkan best.pt ke web dan uji saran otomatis dari kamera serta galeri.
- [ ] Simpan perubahan kode dengan commit dan push ke GitHub. Foto dan data pribadi tetap di luar repo.
- [ ] Deploy, uji tautan dari HP saat laptop mati, lalu siapkan laporan dan demo.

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
