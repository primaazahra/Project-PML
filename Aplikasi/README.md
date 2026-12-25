# Sistem Deteksi Kucing Berdasarkan Variasi Warna Menggunakan YOLO

Proyek UAS Pembelajaran Mesin Lanjut. Kelas: kucing hitam, oranye, dan putih (warna dominan).

## Isi (bagian aplikasi dan pengujian)

| File | Fungsi |
|---|---|
| `deteksi.py` | Deteksi realtime dengan YOLO dan OpenCV |
| `menu.py`, `Jalankan.bat` | Menu untuk menjalankan deteksi |
| `rekap.py` | Rekap akurasi dari data uji |
| `fps.py` | Perbandingan FPS dua model |
| `best.pt` | Model YOLOv8n |
| `best_s.pt` | Model YOLOv8s |
| `training_model2.ipynb` | Training YOLOv8s dan evaluasi kedua model |

## Cara menjalankan

    pip install -r requirements.txt
    python menu.py

Tombol di jendela deteksi: `h`/`o`/`p` mencatat hasil uji (warna asli hitam/oranye/putih), `s` menyimpan screenshot, `q` keluar.

## Penggunaan alat bantu AI

Claude (Anthropic) digunakan sebagai alat bantu dalam proses debugging, perapian struktur kode, serta penyusunan kerangka awal dokumentasi. Seluruh pengumpulan data, pelatihan model, pengujian, dan analisis hasil dilakukan serta diverifikasi secara mandiri oleh tim.
