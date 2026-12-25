"""Merangkum hasil/hasil_uji.csv menjadi akurasi per kondisi."""
import csv
from collections import defaultdict
from pathlib import Path

with open(Path(__file__).resolve().parent / "hasil" / "hasil_uji.csv", newline="") as f:
    data = list(csv.DictReader(f))

for judul, kolom in [("Cahaya", "cahaya"), ("Jarak", "jarak"), ("Warna asli", "asli")]:
    grup = defaultdict(list)
    for d in data:
        grup[d[kolom]].append(int(d["benar"]))
    print(f"\n{judul}")
    for nama, v in grup.items():
        print(f"  {nama:12} {sum(v):3}/{len(v):<3} benar = {100 * sum(v) / len(v):.1f}%")
print(f"\nTotal: {sum(int(d['benar']) for d in data)}/{len(data)}")
