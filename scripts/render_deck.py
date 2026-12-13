#!/usr/bin/env python3
"""Merender setiap slide PPTX menjadi PNG lewat DeckCraft, untuk pemeriksaan visual.

Dipakai saat PowerPoint dan LibreOffice tidak tersedia. DeckCraft dijalankan dengan
control server di 127.0.0.1, lalu setiap slide diminta lewat metode `ui.render` dengan
parameter `slide` yang dihitung dari 0.
Hanya proses DeckCraft yang dibuka skrip ini yang ditutup di akhir.

Pemakaian:
    python3 -I render_deck.py deck.pptx keluaran/
    python3 -I render_deck.py deck.pptx keluaran/ --slides 3,7-9 --scale 2 --lembar 8

`--lembar N` menyusun N slide per lembar kontak, dan memerlukan Pillow.
Letak aplikasi bisa diganti lewat variabel lingkungan DECKCRAFT.
Kode keluar 3 berarti DeckCraft tidak ditemukan atau tidak merespons.
"""

import argparse
import base64
import json
import os
import re
import socket
import subprocess
import sys
import time
import zipfile

DEFAULT_APP = "/Applications/DeckCraft.app/Contents/MacOS/DeckCraft"


def slide_count(deck):
    with zipfile.ZipFile(deck) as zf:
        pres = zf.read("ppt/presentation.xml").decode("utf-8", "ignore")
    return len(re.findall(r"<p:sldId\s", pres))


def parse_slides(spec, total):
    if not spec:
        return list(range(1, total + 1))
    out = []
    for part in spec.split(","):
        a, _, b = part.partition("-")
        out.extend(range(int(a), int(b or a) + 1))
    bad = [n for n in out if not 1 <= n <= total]
    if bad:
        sys.exit(f"Nomor slide di luar 1 sampai {total}: {bad}")
    return out


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def call(port, method, params, timeout=90):
    """Satu permintaan JSON per baris, satu jawaban JSON per baris."""
    with socket.create_connection(("127.0.0.1", port), 5) as s:
        s.settimeout(timeout)
        s.sendall((json.dumps({"id": 1, "method": method, "params": params}) + "\n").encode())
        with s.makefile() as f:
            return json.loads(f.readline())


def wait_ready(proc, port, limit=40):
    """Menunggu sampai slide pertama bisa dirender, karena port terbuka sebelum deck selesai dimuat."""
    end = time.time() + limit
    while time.time() < end and proc.poll() is None:
        try:
            if call(port, "ui.render", {"slide": 0, "scale": 0.2}, 15).get("ok"):
                return True
        except (OSError, ValueError):
            pass
        time.sleep(0.7)
    return False


def sheets(files, out, per):
    from PIL import Image
    cols, w = 2, 990
    for n in range(0, len(files), per):
        ims = [Image.open(f).convert("RGB") for f in files[n:n + per]]
        h = round(ims[0].height * w / ims[0].width)
        rows = -(-len(ims) // cols)
        sheet = Image.new("RGB", (cols * (w + 8), rows * (h + 8)), "grey")
        for k, im in enumerate(ims):
            sheet.paste(im.resize((w, h)), ((k % cols) * (w + 8), (k // cols) * (h + 8)))
        path = os.path.join(out, f"lembar_{n // per + 1:02d}.png")
        sheet.save(path)
        print(path)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("deck")
    ap.add_argument("out")
    ap.add_argument("--slides", help="misalnya 3,7-9. Default semua slide.")
    ap.add_argument("--scale", type=float, default=1.6, help="1 berarti lebar 960 piksel untuk slide 16:9")
    ap.add_argument("--lembar", type=int, default=0, help="jumlah slide per lembar kontak, 0 berarti tanpa lembar")
    args = ap.parse_args()

    app = os.environ.get("DECKCRAFT", DEFAULT_APP)
    if not os.path.exists(app):
        print("DeckCraft tidak ditemukan. Pakai PowerPoint atau renderer PPTX lain.", file=sys.stderr)
        sys.exit(3)
    deck = os.path.abspath(args.deck)
    todo = parse_slides(args.slides, slide_count(deck))
    os.makedirs(args.out, exist_ok=True)

    port = free_port()
    proc = subprocess.Popen([app, "--control", str(port), deck], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    files, failed = [], []
    try:
        if not wait_ready(proc, port):
            print("DeckCraft tidak merespons.", file=sys.stderr)
            sys.exit(3)
        for n in todo:
            res = call(port, "ui.render", {"slide": n - 1, "scale": args.scale})
            if not res.get("ok"):
                failed.append((n, res.get("error")))
                continue
            path = os.path.join(args.out, f"slide_{n:03d}.png")
            with open(path, "wb") as f:
                f.write(base64.b64decode(res["result"]["png"]))
            files.append(path)
    finally:
        proc.terminate()
        try:
            proc.wait(10)
        except subprocess.TimeoutExpired:
            proc.kill()
    print(f"dirender: {len(files)} dari {len(todo)} slide")
    # Parameter yang tidak dikenal diabaikan diam-diam oleh DeckCraft, dan hasilnya slide pertama
    # berulang. Beberapa slide yang semuanya identik berarti render tidak bisa dipercaya.
    if len(files) > 1 and len({open(f, "rb").read() for f in files}) == 1:
        print("Semua hasil identik. Render tidak bisa dipercaya, periksa versi DeckCraft.", file=sys.stderr)
        sys.exit(3)
    for n, err in failed:
        print(f"gagal slide {n}: {err}")
    if args.lembar and files:
        sheets(files, args.out, args.lembar)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
