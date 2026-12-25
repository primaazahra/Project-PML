"""Ukur FPS dua model di laptop ini. Taruh di folder deteksi_kucing bersama best.pt dan best_s.pt."""
import time
from pathlib import Path

import numpy as np
from ultralytics import YOLO

FOLDER = Path(__file__).resolve().parent
frame = np.random.randint(0, 255, (480, 640, 3), dtype=np.uint8)

for nama in ["best.pt", "best_s.pt"]:
    model = YOLO(str(FOLDER / nama))
    for _ in range(10):  # pemanasan
        model.predict(frame, verbose=False)
    mulai = time.perf_counter()
    for _ in range(100):
        model.predict(frame, verbose=False)
    print(f"{nama}: {100 / (time.perf_counter() - mulai):.1f} FPS")
