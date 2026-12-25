"""Jendela menu untuk menjalankan deteksi.py tanpa mengetik perintah."""
import subprocess
import sys
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

FOLDER = Path(__file__).resolve().parent
proses = None


def jalankan(sumber):
    global proses
    if proses and proses.poll() is None:
        messagebox.showinfo("Masih berjalan", "Tutup dulu jendela deteksi (tekan q).")
        return
    perintah = [sys.executable, str(FOLDER / "deteksi.py"), "--source", sumber,
                "--conf", f"{conf.get():.2f}", "--cahaya", cahaya.get(), "--jarak", jarak.get()]
    proses = subprocess.Popen(perintah, cwd=FOLDER)
    status.set("Membuka deteksi, tunggu beberapa detik...")
    pantau()


def pantau():
    kode = proses.poll()
    if kode is None:
        root.after(500, pantau)
    elif kode == 0:
        status.set("Siap.")
    else:
        status.set("Gagal. Lihat pesan di jendela hitam.")


def lihat_rekap():
    if not (FOLDER / "hasil" / "hasil_uji.csv").exists():
        messagebox.showinfo("Rekap", "Belum ada data uji. Tekan h, o, atau p di jendela deteksi.")
        return
    r = subprocess.run([sys.executable, str(FOLDER / "rekap.py")], capture_output=True, text=True)
    messagebox.showinfo("Rekap Hasil Uji", r.stdout or r.stderr)


def pilih_file():
    path = filedialog.askopenfilename(
        filetypes=[("Foto/video", "*.jpg *.jpeg *.png *.bmp *.webp *.mp4 *.avi *.mov *.mkv")])
    if path:
        jalankan(path)


root = tk.Tk()
root.title("Deteksi Warna Kucing")
root.resizable(False, False)
f = ttk.Frame(root, padding=16)
f.grid()

kamera = tk.StringVar(value="Bawaan laptop (0)")
conf = tk.DoubleVar(value=0.5)
cahaya = tk.StringVar(value="terang")
jarak = tk.StringVar(value="1m")
status = tk.StringVar(value="Siap.")

baris = [
    ("Kamera", ttk.Combobox(f, textvariable=kamera, state="readonly",
                            values=["Bawaan laptop (0)", "Eksternal (1)", "Lainnya (2)"])),
    ("Confidence", tk.Scale(f, variable=conf, from_=0.25, to=0.9, resolution=0.05, orient="horizontal")),
    ("Cahaya", ttk.Combobox(f, textvariable=cahaya, values=["terang", "redup"])),
    ("Jarak", ttk.Combobox(f, textvariable=jarak, values=["1m", "2m", "3m"])),
]
for i, (label, isi) in enumerate(baris):
    ttk.Label(f, text=label).grid(row=i, column=0, sticky="w", pady=4, padx=(0, 12))
    isi.grid(row=i, column=1, sticky="ew", pady=4)

ttk.Button(f, text="Mulai Webcam", command=lambda: jalankan(kamera.get()[-2])).grid(
    row=5, column=0, columnspan=2, sticky="ew", pady=(12, 4))
ttk.Button(f, text="Pilih Foto / Video", command=pilih_file).grid(row=6, column=0, columnspan=2, sticky="ew")
ttk.Button(f, text="Lihat Rekap Hasil Uji", command=lihat_rekap).grid(row=9, column=0, columnspan=2, sticky="ew", pady=(8, 0))
ttk.Label(f, text="Di jendela deteksi: h/o/p = catat uji, s = simpan, q = keluar").grid(
    row=7, column=0, columnspan=2, pady=(12, 0))
ttk.Label(f, textvariable=status).grid(row=8, column=0, columnspan=2)

root.mainloop()
