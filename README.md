# Outfit Kampus

Buka demo.html di Chrome atau Edge. Pilih lokasi, alas kaki, dan atasan. Kamera perlu izin browser. Unggah foto juga tersedia. Demo ini memakai pilihan manual dan tidak mengirim foto ke server.

## Skenario demo

Pilih Crocs dan crop top dengan outer terbuka di kelas reguler. Hasilnya sesuai. Ganti lokasi ke pintu ruang ujian untuk melihat alasan penolakan. Kembali ke kelas reguler dan pilih crop top tanpa outer untuk mencoba aturan kedua.

## Training dan web Python

1. Unggah Latihan_Outfit.ipynb ke Google Colab dan jalankan sampai langkah 2. Empat kelas di bagian dataset masih contoh. Sebelum anotasi, sepakati daftar kelas dan urutannya. Untuk aturan demo, bedakan crocs, sepatu, sandal, crop_top, outer dan atasan_biasa. Gunakan satu label outer untuk outer terbuka maupun tertutup yang dipakai.
2. Simpan foto dan data KTM di luar repositori. Gunakan kartu contoh tanpa identitas. Pisahkan orang di data latih, validasi dan uji. Sesuaikan daftar kelas notebook dengan ekspor anotasi sebelum training.
3. Letakkan best.pt hasil training sendiri di samping app.py. Dalam lingkungan Python khusus proyek, jalankan perintah berikut dari folder ini.

    python -m pip install -r requirements.txt
    python -m streamlit run app.py

Web Streamlit saat ini menampilkan pratinjau atau kotak deteksi jika model tersedia. Aturan demo belum terhubung ke prediksi. Evaluasi KTM, bawahan dan aturan poster lainnya masih dalam pengembangan. Git hanya menyertakan berkas yang diizinkan di .gitignore. Periksa daftar tersebut sebelum menambahkan kode baru.
