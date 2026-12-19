# -*- coding: utf-8 -*-
"""Install Grok-generated stills and videos into the Ola 3 projects."""
from __future__ import annotations

import os
import shutil
import subprocess

import numpy as np
from PIL import Image

SRC = r"C:\Users\user\.grok\agent-host-daemon\projects\c-Users-user-Desktop-set-de-paginas-web\assets"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "generated_projects"))


def webp(src, dest, quality=86):
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    im = Image.open(src).convert("RGB")
    im.save(dest, "WEBP", quality=quality, method=4)


def key_green(src, dest):
    im = Image.open(src).convert("RGBA")
    arr = np.asarray(im).astype(np.int16)
    r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
    green = (g > 140) & (g > r + 40) & (g > b + 40)
    # soften edges
    alpha = np.where(green, 0, 255).astype(np.uint8)
    arr[..., 3] = alpha
    out = Image.fromarray(arr.astype(np.uint8), "RGBA")
    bbox = out.getbbox()
    if bbox:
        out = out.crop(bbox)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    out.save(dest, "WEBP", quality=90, method=4)


def key_beige(src, dest, tol=28):
    im = Image.open(src).convert("RGBA")
    arr = np.asarray(im).astype(np.int16)
    corners = np.concatenate([
        arr[0:8, 0:8, :3].reshape(-1, 3),
        arr[0:8, -8:, :3].reshape(-1, 3),
        arr[-8:, 0:8, :3].reshape(-1, 3),
        arr[-8:, -8:, :3].reshape(-1, 3),
    ])
    bg = np.median(corners, axis=0)
    dist = np.abs(arr[..., :3] - bg).sum(axis=2)
    alpha = np.clip((dist - tol) * 8, 0, 255).astype(np.uint8)
    arr[..., 3] = alpha
    out = Image.fromarray(arr.astype(np.uint8), "RGBA")
    bbox = out.getbbox()
    if bbox:
        out = out.crop(bbox)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    out.save(dest, "WEBP", quality=88, method=4)


def encode_all_intra(src, dest):
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    subprocess.check_call([
        "ffmpeg", "-y", "-i", src, "-an",
        "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high",
        "-pix_fmt", "yuv420p", "-crf", "20",
        "-g", "1", "-keyint_min", "1", "-sc_threshold", "0",
        "-movflags", "+faststart", dest,
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    # Ombry
    for i in range(1, 15):
        webp(os.path.join(SRC, f"ombry-{i:02d}.jpg"), os.path.join(ROOT, "prod-ombry", "assets", "images", f"ombry-{i:02d}.webp"))

    # Halven keyed bikes
    for name in ("magenta", "sapphire", "copper", "violet"):
        key_green(
            os.path.join(SRC, f"halven-{name}.jpg"),
            os.path.join(ROOT, "prod-halven", "assets", "images", f"halven-{name}.webp"),
        )

    # Renn stills
    renn23 = os.path.join(SRC, "renn-23-2.jpg")
    if not os.path.isfile(renn23):
        renn23 = os.path.join(SRC, "renn-23.jpg")
    for i in range(1, 25):
        src = renn23 if i == 23 else os.path.join(SRC, f"renn-{i:02d}.jpg")
        webp(src, os.path.join(ROOT, "prod-renn", "assets", "images", f"renn-{i:02d}.webp"))

    # Cordex stills
    webp(os.path.join(SRC, "cordex-hero.jpg"), os.path.join(ROOT, "prod-cordex", "assets", "images", "cordex-hero-poster.webp"))
    Image.open(os.path.join(SRC, "cordex-hero-start.png")).convert("RGB").save(
        os.path.join(ROOT, "prod-cordex", "assets", "hero-poster.jpg"), quality=88
    )
    for i in range(5):
        src = os.path.join(SRC, f"cordex-s{i}.jpg")
        webp(src, os.path.join(ROOT, "prod-cordex", "assets", "images", f"cordex-s{i}-bg.webp"))
        webp(src, os.path.join(ROOT, "prod-cordex", "assets", "images", f"cordex-s{i}-cable.webp"), quality=88)
    encode_all_intra(
        os.path.join(SRC, "cordex-hero.mp4"),
        os.path.join(ROOT, "prod-cordex", "assets", "video", "cordex-hero.mp4"),
    )

    # Kalapa
    webp(os.path.join(SRC, "kalapa-hero.jpg"), os.path.join(ROOT, "prod-kalapa", "assets", "images", "kalapa-hero.webp"))
    Image.open(os.path.join(SRC, "kalapa-hero.jpg")).convert("RGB").save(
        os.path.join(ROOT, "prod-kalapa", "assets", "hero-poster.jpg"), quality=88
    )
    for key in ("classic", "pandan", "gula", "coffee", "salted", "ube"):
        key_beige(
            os.path.join(SRC, f"kalapa-jar-{key}.jpg"),
            os.path.join(ROOT, "prod-kalapa", "assets", "images", f"kalapa-jar-{key}.webp"),
        )
    # five crops from the chunk sheet
    sheet = Image.open(os.path.join(SRC, "kalapa-chunks.jpg")).convert("RGB")
    w, h = sheet.size
    boxes = [
        (0, 0, w // 2, h // 2),
        (w // 2, 0, w, h // 2),
        (0, h // 2, w // 2, int(h * 0.78)),
        (w // 2, int(h * 0.42), w, h),
        (int(w * 0.22), int(h * 0.55), int(w * 0.72), h),
    ]
    tmp = os.path.join(SRC, "_chunk_crop.jpg")
    for i, box in enumerate(boxes, 1):
        sheet.crop(box).save(tmp, quality=92)
        key_beige(tmp, os.path.join(ROOT, "prod-kalapa", "assets", "images", f"kalapa-chunk-{i}.webp"), tol=22)
    if os.path.isfile(tmp):
        os.remove(tmp)
    webp(os.path.join(SRC, "kalapa-story.jpg"), os.path.join(ROOT, "prod-kalapa", "assets", "images", "kalapa-story.webp"))
    encode_all_intra(
        os.path.join(SRC, "kalapa-coconut.mp4"),
        os.path.join(ROOT, "prod-kalapa", "assets", "video", "kalapa-clip-a.mp4"),
    )
    encode_all_intra(
        os.path.join(SRC, "kalapa-story.mp4"),
        os.path.join(ROOT, "prod-kalapa", "assets", "video", "kalapa-story.mp4"),
    )
    clip_b = os.path.join(SRC, "kalapa-clip-b.mp4")
    if os.path.isfile(clip_b):
        encode_all_intra(clip_b, os.path.join(ROOT, "prod-kalapa", "assets", "video", "kalapa-clip-b.mp4"))
    vid_dir = os.path.join(ROOT, "prod-renn", "assets", "video")
    os.makedirs(vid_dir, exist_ok=True)
    for i in range(1, 21):
        src = os.path.join(SRC, f"renn-{i:02d}.mp4")
        if os.path.isfile(src):
            shutil.copy2(src, os.path.join(vid_dir, f"renn-{i:02d}.mp4"))
    print("installed stills and videos")


if __name__ == "__main__":
    main()
