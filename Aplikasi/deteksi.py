"""Deteksi warna kucing realtime (YOLO + OpenCV).

Tombol (klik dulu jendela videonya):
  h = catat uji, warna asli HITAM
  o = catat uji, warna asli ORANYE
  p = catat uji, warna asli PUTIH
  s = simpan screenshot
  q = keluar
"""
import argparse
import csv
import time
from datetime import datetime
from pathlib import Path

import cv2
from ultralytics import YOLO

FOLDER = Path(__file__).resolve().parent
NAMA = {"black_cat": "kucing hitam", "orange_cat": "kucing oranye", "white_cat": "kucing putih"}
TOMBOL = {ord("h"): "black_cat", ord("o"): "orange_cat", ord("p"): "white_cat"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default="0", help="0 = webcam, atau path video/foto")
    ap.add_argument("--model", default=str(FOLDER / "best.pt"))
    ap.add_argument("--conf", type=float, default=0.5)
    ap.add_argument("--cahaya", default="terang", help="catatan kondisi, mis. terang/redup")
    ap.add_argument("--jarak", default="1m", help="catatan jarak, mis. 1m/2m/3m")
    ap.add_argument("--tanpa-tampilan", action="store_true", help="proses tanpa membuka jendela")
    a = ap.parse_args()

    model = YOLO(a.model)
    foto = Path(a.source).suffix.lower() in {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
    if foto:
        gambar = cv2.imread(a.source)
        cap = None
        if gambar is None:
            raise SystemExit(f"Foto tidak bisa dibuka: {a.source}")
    else:
        cap = cv2.VideoCapture(int(a.source) if a.source.isdigit() else a.source)
        if not cap.isOpened():
            raise SystemExit("Kamera/video tidak bisa dibuka. Coba --source 1, atau cek izin kamera.")

    hasil = FOLDER / "hasil"
    hasil.mkdir(exist_ok=True)
    log = hasil / "hasil_uji.csv"
    sebelumnya, fps, jumlah = time.perf_counter(), 0.0, 0

    while True:
        if foto:
            frame = gambar.copy()
        else:
            ok, frame = cap.read()
            if not ok:
                break

        r = model.predict(frame, conf=a.conf, agnostic_nms=True, verbose=False)[0]
        deteksi = sorted(
            [(r.names[int(b.cls)], float(b.conf), [int(v) for v in b.xyxy[0]]) for b in r.boxes],
            key=lambda d: d[1], reverse=True)

        sekarang = time.perf_counter()
        sesaat = 1 / max(sekarang - sebelumnya, 1e-6)
        sebelumnya = sekarang
        fps = sesaat if jumlah <= 1 else 0.9 * fps + 0.1 * sesaat
        jumlah += 1

        for kelas, conf, (x1, y1, x2, y2) in deteksi:
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            teks = f"{NAMA.get(kelas, kelas)} {conf:.2f}"
            cv2.putText(frame, teks, (x1, max(y1 - 8, 20)), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        if not foto:
            cv2.putText(frame, f"FPS: {fps:.1f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)

        if a.tanpa_tampilan:
            cv2.imwrite(str(hasil / "frame_terakhir.jpg"), frame)
            if foto:
                print(deteksi)
                break
            continue

        cv2.imshow("Deteksi Warna Kucing", frame)
        k = cv2.waitKey(0 if foto else 1) & 0xFF
        if k == ord("q"):
            break
        if k == ord("s") or k in TOMBOL:
            nama_file = f"{datetime.now():%Y%m%d_%H%M%S_%f}.jpg"
            cv2.imwrite(str(hasil / nama_file), frame)
            print("Disimpan:", nama_file)
        if k in TOMBOL:
            asli = TOMBOL[k]
            # hanya deteksi dengan confidence tertinggi yang dinilai
            tebakan, conf = (deteksi[0][0], deteksi[0][1]) if deteksi else ("tidak_terdeteksi", 0.0)
            baru = not log.exists()
            with open(log, "a", newline="") as f:
                w = csv.writer(f)
                if baru:
                    w.writerow(["waktu", "cahaya", "jarak", "asli", "prediksi", "confidence", "fps", "benar", "file"])
                w.writerow([datetime.now().isoformat(timespec="seconds"), a.cahaya, a.jarak, asli, tebakan,
                            f"{conf:.2f}", "" if foto else f"{fps:.1f}", int(asli == tebakan), nama_file])
            print(f"Tercatat: asli={asli}, prediksi={tebakan}")
        if foto:
            break

    if cap:
        cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
