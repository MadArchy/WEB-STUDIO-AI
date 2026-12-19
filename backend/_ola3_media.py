# -*- coding: utf-8 -*-
"""Local media rebuild for Ola 3. Procedural, richer than the first pass."""
from __future__ import annotations

import math
import os
import random
import shutil
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "generated_projects"))
TMP = os.path.join(os.path.dirname(__file__), "_ola3_frames")


def font(size, bold=False, serif=False):
    windir = os.environ.get("WINDIR", r"C:\Windows")
    if serif:
        name = "georgiab.ttf" if bold else "georgia.ttf"
    else:
        name = "segoeuib.ttf" if bold else "segoeui.ttf"
    path = os.path.join(windir, "Fonts", name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def save_webp(im, path, quality=86):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path, "WEBP", quality=quality, method=4)


def grain(im, amount=10, seed=1):
    rng = np.random.default_rng(seed)
    arr = np.asarray(im).astype(np.int16)
    noise = rng.integers(-amount, amount + 1, arr.shape[:2], dtype=np.int16)
    arr[..., 0] = np.clip(arr[..., 0] + noise, 0, 255)
    arr[..., 1] = np.clip(arr[..., 1] + noise, 0, 255)
    arr[..., 2] = np.clip(arr[..., 2] + noise, 0, 255)
    return Image.fromarray(arr.astype(np.uint8), im.mode if im.mode == "RGBA" else "RGB")


def encode(frames_dir, out_mp4, fps=24, crf=20):
    os.makedirs(os.path.dirname(out_mp4), exist_ok=True)
    cmd = [
        "ffmpeg", "-y", "-framerate", str(fps),
        "-i", os.path.join(frames_dir, "f_%03d.png"),
        "-an", "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high",
        "-pix_fmt", "yuv420p", "-crf", str(crf),
        "-g", "1", "-keyint_min", "1", "-sc_threshold", "0",
        "-movflags", "+faststart", out_mp4,
    ]
    subprocess.check_call(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def night_portrait(kind, w, h, seed):
    rng = random.Random(seed)
    img = Image.new("RGB", (w, h), (18, 12, 28))
    px = img.load()
    # sky gradient + wet street
    for y in range(h):
        t = y / h
        if t < 0.62:
            r = int(28 + 40 * (1 - t) + rng.randint(0, 6))
            g = int(16 + 18 * t)
            b = int(42 + 30 * (1 - t))
        else:
            wet = (y - int(h * 0.62)) / (h * 0.38)
            r = int(22 + 18 * wet)
            g = int(20 + 10 * wet)
            b = int(36 + 16 * (1 - wet))
        for x in range(w):
            px[x, y] = (min(255, r), min(255, g), min(255, b))
    dr = ImageDraw.Draw(img, "RGBA")
    # lamp glow
    lx = int(w * (0.28 if kind % 2 == 0 else 0.72))
    ly = int(h * 0.28)
    for i, rad in enumerate((180, 110, 54, 22)):
        a = 28 + i * 28
        dr.ellipse((lx - rad, ly - rad, lx + rad, ly + int(rad * 0.7)), fill=(255, 196, 120, a))
    dr.rectangle((lx - 3, ly, lx + 3, int(h * 0.66)), fill=(40, 32, 36, 220))
    dr.ellipse((lx - 16, ly - 10, lx + 16, ly + 12), fill=(255, 214, 150, 230))
    # reflections
    for i in range(18):
        x = rng.randint(0, w)
        y = int(h * 0.64) + rng.randint(0, int(h * 0.3))
        dr.line((x, y, x + rng.randint(-20, 20), y + rng.randint(8, 40)), fill=(220, 180, 140, 40), width=2)
    # figure, fully covered
    cx = w // 2 + rng.randint(-30, 30)
    coat = [(48, 28, 62), (62, 36, 70), (36, 32, 58), (70, 42, 64), (42, 40, 72)][kind % 5]
    top = int(h * 0.34)
    # hood / head
    dr.ellipse((cx - 46, top, cx + 46, top + 78), fill=(28, 22, 30, 255))
    dr.pieslice((cx - 58, top - 8, cx + 58, top + 92), 200, 340, fill=coat + (255,))
    # coat body
    dr.polygon(
        [(cx - 78, top + 70), (cx + 78, top + 70), (cx + 110, int(h * 0.78)), (cx - 110, int(h * 0.78))],
        fill=coat + (255,),
    )
    dr.polygon(
        [(cx - 40, top + 78), (cx + 8, top + 78), (cx + 18, int(h * 0.76)), (cx - 52, int(h * 0.76))],
        fill=(coat[0] + 18, coat[1] + 10, coat[2] + 12, 180),
    )
    # umbrella sometimes
    if kind in (0, 1, 6, 11):
        uy = top - 36
        dr.pieslice((cx - 130, uy - 40, cx + 130, uy + 70), 200, 340, fill=(210, 206, 214, 210))
        dr.line((cx, uy + 16, cx, top + 40), fill=(30, 24, 28, 255), width=3)
    # rain
    for i in range(90):
        x = rng.randint(0, w)
        y = rng.randint(0, h)
        dr.line((x, y, x - 6, y + 18), fill=(210, 214, 230, 70), width=1)
    img = img.filter(ImageFilter.GaussianBlur(0.4))
    img = grain(img, 9, seed)
    # vignette
    vig = Image.new("L", (w, h), 0)
    vd = ImageDraw.Draw(vig)
    vd.ellipse((-40, -20, w + 40, h + 40), fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(48))
    dark = Image.new("RGB", (w, h), (8, 6, 12))
    img = Image.composite(img, dark, vig)
    return img


def bike(paint, w=1600, h=860):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img, "RGBA")
    # shadow
    dr.ellipse((280, 700, 1280, 790), fill=(10, 6, 10, 70))
    # wheels
    def wheel(cx, cy, r):
        dr.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(18, 18, 20, 255))
        dr.ellipse((cx - r + 18, cy - r + 18, cx + r - 18, cy + r - 18), fill=(210, 212, 216, 255))
        dr.ellipse((cx - r + 46, cy - r + 46, cx + r - 46, cy + r - 46), fill=(32, 32, 36, 255))
        for k in range(8):
            a = k * math.pi / 4
            dr.line((cx, cy, cx + math.cos(a) * (r - 28), cy + math.sin(a) * (r - 28)), fill=(180, 182, 188, 255), width=4)
        dr.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=(24, 24, 26, 255))
    wheel(430, 560, 168)
    wheel(1120, 560, 176)
    # swingarm / frame
    dark = tuple(max(0, c - 40) for c in paint)
    lite = tuple(min(255, c + 48) for c in paint)
    dr.polygon([(500, 470), (980, 430), (1040, 500), (560, 560)], fill=dark + (255,))
    dr.polygon([(620, 390), (980, 300), (1080, 360), (700, 470)], fill=paint + (255,))
    # tank
    dr.polygon([(640, 340), (900, 250), (1040, 310), (980, 400), (700, 430)], fill=paint + (255,))
    dr.polygon([(700, 300), (900, 262), (980, 300), (760, 360)], fill=lite + (180,))
    # seat and tail
    dr.polygon([(980, 300), (1240, 250), (1320, 300), (1120, 360)], fill=dark + (255,))
    dr.polygon([(1180, 270), (1360, 230), (1388, 268), (1240, 310)], fill=paint + (255,))
    # fairing nose
    dr.polygon([(1040, 330), (1280, 300), (1420, 390), (1280, 470), (1080, 430)], fill=paint + (255,))
    dr.ellipse((1320, 340, 1410, 410), fill=(255, 236, 190, 240))
    dr.ellipse((1344, 356, 1388, 396), fill=(255, 248, 220, 255))
    # fork
    dr.line((1180, 430, 1120, 560), fill=(200, 200, 206, 255), width=10)
    dr.line((1220, 430, 1160, 560), fill=(160, 160, 168, 255), width=8)
    # exhaust
    dr.rounded_rectangle((560, 560, 980, 610), radius=18, fill=(168, 170, 176, 255))
    dr.ellipse((940, 556, 1010, 616), fill=(120, 122, 128, 255))
    # handle
    dr.line((1080, 300, 1160, 250), fill=(30, 30, 34, 255), width=8)
    dr.ellipse((1140, 232, 1184, 262), fill=(20, 20, 22, 255))
    # windshield
    dr.polygon([(1120, 300), (1240, 250), (1280, 290), (1160, 330)], fill=(180, 200, 220, 90))
    return img.filter(ImageFilter.SMOOTH)


def renn_still(i, title, w=960, h=540, t=0.0):
    palettes = [
        ((28, 18, 16), (214, 150, 96), (255, 220, 170)),
        ((12, 12, 16), (180, 180, 190), (240, 240, 236)),
        ((40, 16, 28), (220, 90, 120), (255, 200, 180)),
        ((10, 22, 28), (70, 160, 170), (200, 240, 230)),
        ((22, 14, 36), (150, 110, 220), (230, 210, 255)),
        ((16, 24, 18), (120, 180, 90), (220, 240, 190)),
    ]
    bg, mid, hi = palettes[i % len(palettes)]
    img = Image.new("RGB", (w, h), bg)
    dr = ImageDraw.Draw(img, "RGBA")
    shift = math.sin(t * math.pi * 2) * 28
    # cinematic plate
    dr.rectangle((0, 0, w, h), fill=bg + (255,))
    dr.ellipse((80 + shift, 70, 520 + shift, 430), fill=mid + (210,))
    dr.ellipse((300 - shift, 140, 700 - shift, 500), fill=hi + (90,))
    dr.rectangle((0, int(h * 0.72), w, h), fill=(8, 8, 10, 160))
    # ui chrome of a site preview
    dr.rounded_rectangle((36, 28, w - 36, h - 28), radius=18, outline=(255, 255, 255, 40), width=2)
    dr.text((64, 52), title, font=font(42, bold=True), fill=(245, 242, 236, 255))
    dr.text((64, 112), "Motion preview", font=font(20), fill=(210, 206, 200, 220))
    # moving accent
    ax = 64 + int((0.5 + 0.5 * math.sin(t * math.pi * 2)) * 420)
    dr.rounded_rectangle((ax, 430, ax + 160, 468), radius=8, fill=hi + (230,))
    for k in range(5):
        y = 180 + k * 36
        ww = 180 + int(40 * math.sin(t * 6 + k))
        dr.rounded_rectangle((64, y, 64 + ww, y + 10), radius=4, fill=(255, 255, 255, 50))
    return img


def coconut_frame(t, w=1280, h=720, pour=False):
    img = Image.new("RGB", (w, h), (222, 213, 196))
    dr = ImageDraw.Draw(img, "RGBA")
    cx, cy, r = w // 2, int(h * 0.48), 168
    # husk
    dr.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(92, 58, 38, 255))
    # fibers
    rng = random.Random(3)
    for i in range(220):
        a = rng.random() * math.pi * 2
        x = cx + math.cos(a) * r
        y = cy + math.sin(a) * r
        dr.line((x, y, x + math.cos(a) * 16, y + math.sin(a) * 16), fill=(70, 44, 30, 180), width=1)
    split = max(0.0, min(1.0, (t - 0.15) / 0.55))
    gap = int(8 + split * 70)
    # pale cut
    dr.polygon(
        [(cx, cy - r + 8), (cx - gap, cy + 10), (cx, cy + 36), (cx + gap, cy + 10)],
        fill=(236, 226, 206, 255),
    )
    if split > 0.35:
        flesh = int((split - 0.35) / 0.65 * 46)
        dr.ellipse((cx - 28 - flesh // 3, cy - 8, cx + 28 + flesh // 3, cy + 40 + flesh // 2), fill=(244, 236, 220, 255))
    # highlight
    dr.ellipse((cx - 70, cy - 90, cx - 10, cy - 30), fill=(140, 96, 64, 70))
    if pour or t > 0.72:
        p = max(0.0, min(1.0, (t - 0.72) / 0.28 if not pour else t))
        # jar
        jx, jy = cx, int(h * 0.78)
        dr.rounded_rectangle((jx - 70, jy - 20, jx + 70, jy + 90), radius=16, fill=(214, 168, 96, 255))
        fill_h = int(10 + p * 70)
        dr.rectangle((jx - 58, jy + 70 - fill_h, jx + 58, jy + 78), fill=(232, 196, 120, 255))
        # stream
        if p < 0.95:
            dr.polygon([(cx - 8, cy + 40), (cx + 8, cy + 40), (jx + 6, jy - 18), (jx - 6, jy - 18)], fill=(232, 196, 120, 230))
    return img


def cordex_frame(t, w=1280, h=720):
    img = Image.new("RGB", (w, h), (12, 12, 14))
    arr = np.zeros((h, w, 3), dtype=np.uint8)
    yy, xx = np.mgrid[0:h, 0:w]
    weave = ((xx * 3 + yy) % 7 < 3).astype(np.uint8)
    arr[..., 0] = 16 + weave * 8
    arr[..., 1] = 16 + weave * 8
    arr[..., 2] = 18 + weave * 8
    img = Image.fromarray(arr, "RGB")
    dr = ImageDraw.Draw(img, "RGBA")
    zoom = 1.0 + t * 0.18
    open_amt = t
    cy = h // 2
    # tubes
    for i, (yoff, col) in enumerate(((-150, (150, 168, 176)), (10, (120, 138, 150)), (160, (164, 176, 184)))):
        y = int(cy + yoff * zoom)
        thick = int(54 * zoom)
        dr.rounded_rectangle((40, y - thick // 2, w - 40, y + thick // 2), radius=thick // 2, fill=col + (255,))
        dr.rounded_rectangle((40, y - thick // 2, w - 40, y - thick // 2 + 10), radius=6, fill=(220, 230, 236, 80))
    # sleeve halves parting
    gap = int(20 + open_amt * 220)
    sleeve = (28, 30, 34, 245)
    edge = (70, 74, 80, 255)
    left = w // 2 - gap
    right = w // 2 + gap
    dr.rounded_rectangle((int(w * 0.18), cy - int(120 * zoom), left, cy + int(130 * zoom)), radius=28, fill=sleeve)
    dr.rounded_rectangle((right, cy - int(120 * zoom), int(w * 0.82), cy + int(130 * zoom)), radius=28, fill=sleeve)
    # braid lines
    for x in range(int(w * 0.2), left, 14):
        dr.line((x, cy - 100, x + 18, cy + 110), fill=edge, width=2)
    for x in range(right, int(w * 0.8), 14):
        dr.line((x, cy - 100, x - 18, cy + 110), fill=edge, width=2)
    # carbon seam light
    dr.line((w // 2, cy - 90, w // 2, cy + 100), fill=(180, 190, 200, int(40 + 80 * open_amt)), width=2)
    return img


def jar_image(name, fill, w=720, h=980):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img, "RGBA")
    cx = w // 2
    # glass body
    dr.rounded_rectangle((cx - 150, 210, cx + 150, 860), radius=46, fill=(255, 255, 255, 36))
    dr.rounded_rectangle((cx - 138, 300, cx + 138, 840), radius=36, fill=fill + (235,))
    # lid
    dr.rounded_rectangle((cx - 118, 150, cx + 118, 230), radius=16, fill=(28, 22, 18, 255))
    dr.ellipse((cx - 118, 132, cx + 118, 176), fill=(48, 38, 30, 255))
    # label
    dr.rounded_rectangle((cx - 112, 430, cx + 112, 640), radius=8, fill=(243, 236, 224, 245))
    dr.text((cx, 490), "KALAPA", font=font(36, serif=True), fill=(81, 55, 43, 255), anchor="mm")
    dr.text((cx, 560), name, font=font(28, serif=True), fill=(120, 78, 52, 255), anchor="mm")
    # highlight
    dr.rounded_rectangle((cx - 120, 250, cx - 78, 800), radius=16, fill=(255, 255, 255, 50))
    dr.ellipse((cx - 90, 820, cx + 90, 880), fill=(40, 24, 16, 50))
    return img


def chunk_image(seed):
    img = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img, "RGBA")
    rng = random.Random(seed)
    col = (236, 228, 210, 255)
    pts = []
    for i in range(7):
        a = i / 7 * math.pi * 2
        rr = 70 + rng.randint(-16, 18)
        pts.append((128 + math.cos(a) * rr, 128 + math.sin(a) * rr * 0.8))
    dr.polygon(pts, fill=col)
    dr.polygon([(p[0] + 8, p[1] + 6) for p in pts[:4]], fill=(210, 196, 170, 180))
    return img


def story_frame(t, w=1280, h=720):
    img = Image.new("RGB", (w, h), (231, 223, 210))
    base = jar_image("Classic", (214, 164, 86), 520, 700)
    img.paste(base, (80, 40), base)
    dr = ImageDraw.Draw(img, "RGBA")
    dip = int(20 * math.sin(t * math.pi * 2))
    # toast
    dr.rounded_rectangle((520, 250 + dip, 860, 470 + dip), radius=18, fill=(214, 168, 96, 255))
    dr.rounded_rectangle((548, 278 + dip, 832, 442 + dip), radius=12, fill=(232, 196, 130, 255))
    # drip
    dr.ellipse((760, 450 + dip, 790, 520 + dip), fill=(214, 160, 80, 230))
    return img


def build_ombry():
    out = os.path.join(ROOT, "prod-ombry", "assets", "images")
    sizes = [
        (520, 980), (640, 960), (560, 840), (540, 940), (560, 900), (540, 1000),
        (820, 860), (760, 820), (800, 920), (760, 850), (840, 890), (740, 840),
        (800, 910), (800, 850),
    ]
    for i, (w, h) in enumerate(sizes):
        im = night_portrait(i, w, h, 40 + i)
        save_webp(im, os.path.join(out, f"ombry-{i+1:02d}.webp"), 84)


def build_halven():
    out = os.path.join(ROOT, "prod-halven", "assets", "images")
    paints = {
        "magenta": (168, 52, 112),
        "sapphire": (28, 78, 156),
        "copper": (148, 86, 58),
        "violet": (112, 86, 186),
    }
    for name, col in paints.items():
        save_webp(bike(col), os.path.join(out, f"halven-{name}.webp"), 90)


def build_renn():
    titles = [
        "Glaze", "Obsidian", "Try The Look", "Loops Store", "Runway Lookbook", "3D Portfolio",
        "Virtual Fitting", "Shelf Hero", "Orvante Agency", "Orbit Sphere", "Reelmark", "Lena Varga",
        "Ink Reveal", "Living Portrait", "Solar Fog", "AXON", "Clothing Rail", "Facet Glass",
        "Nomi Agent", "Stellarmind", "VHS Archive", "Saffron Field", "Roadster 3D", "Card Story",
    ]
    img_dir = os.path.join(ROOT, "prod-renn", "assets", "images")
    vid_dir = os.path.join(ROOT, "prod-renn", "assets", "video")
    os.makedirs(vid_dir, exist_ok=True)
    for i, title in enumerate(titles):
        still = renn_still(i, title, t=0.15)
        save_webp(still, os.path.join(img_dir, f"renn-{i+1:02d}.webp"), 84)
        if i >= 20:
            continue
        frame_dir = os.path.join(TMP, f"renn{i:02d}")
        if os.path.isdir(frame_dir):
            shutil.rmtree(frame_dir)
        os.makedirs(frame_dir)
        for f in range(16):
            fr = renn_still(i, title, 640, 360, t=f / 16)
            fr.save(os.path.join(frame_dir, f"f_{f:03d}.png"))
        encode(frame_dir, os.path.join(vid_dir, f"renn-{i+1:02d}.mp4"), fps=12, crf=24)
        shutil.rmtree(frame_dir)


def build_cordex():
    vid = os.path.join(ROOT, "prod-cordex", "assets", "video", "cordex-hero.mp4")
    poster = os.path.join(ROOT, "prod-cordex", "assets", "images", "cordex-hero-poster.webp")
    frame_dir = os.path.join(TMP, "cordex")
    if os.path.isdir(frame_dir):
        shutil.rmtree(frame_dir)
    os.makedirs(frame_dir)
    n = 48
    for i in range(n):
        fr = cordex_frame(i / (n - 1))
        fr.save(os.path.join(frame_dir, f"f_{i:03d}.png"))
        if i == 0:
            save_webp(fr, poster, 86)
            fr.convert("RGB").save(os.path.join(ROOT, "prod-cordex", "assets", "hero-poster.jpg"), quality=86)
    encode(frame_dir, vid, fps=24, crf=22)
    shutil.rmtree(frame_dir)
    # scenes
    img_dir = os.path.join(ROOT, "prod-cordex", "assets", "images")
    tints = [(40, 48, 56), (48, 32, 64), (56, 40, 28), (28, 40, 52), (36, 48, 32)]
    for i, tint in enumerate(tints):
        bg = Image.new("RGB", (1280, 720), tint)
        bg = grain(bg, 12, 10 + i)
        save_webp(bg, os.path.join(img_dir, f"cordex-s{i}-bg.webp"), 80)
        cable = cordex_frame(0.35 + i * 0.1)
        # punch dark so cable reads over blurred bg
        save_webp(cable, os.path.join(img_dir, f"cordex-s{i}-cable.webp"), 82)


def build_kalapa():
    img_dir = os.path.join(ROOT, "prod-kalapa", "assets", "images")
    vid_dir = os.path.join(ROOT, "prod-kalapa", "assets", "video")
    hero = coconut_frame(0.0)
    save_webp(hero, os.path.join(img_dir, "kalapa-hero.webp"), 86)
    hero.save(os.path.join(ROOT, "prod-kalapa", "assets", "hero-poster.jpg"), quality=86)
    flavs = [
        ("classic", "Classic", (214, 164, 86)),
        ("pandan", "Pandan", (120, 168, 78)),
        ("gula", "Gula Melaka", (150, 84, 42)),
        ("coffee", "Coffee", (122, 78, 48)),
        ("salted", "Salted", (226, 214, 186)),
        ("ube", "Ube", (132, 78, 176)),
    ]
    for key, name, col in flavs:
        save_webp(jar_image(name, col), os.path.join(img_dir, f"kalapa-jar-{key}.webp"), 88)
    for i in range(1, 6):
        save_webp(chunk_image(i), os.path.join(img_dir, f"kalapa-chunk-{i}.webp"), 86)
    save_webp(story_frame(0.0), os.path.join(img_dir, "kalapa-story.webp"), 86)

    def seq(name, n, painter, fps, out_name):
        d = os.path.join(TMP, name)
        if os.path.isdir(d):
            shutil.rmtree(d)
        os.makedirs(d)
        for i in range(n):
            painter(i / max(1, n - 1)).save(os.path.join(d, f"f_{i:03d}.png"))
        encode(d, os.path.join(vid_dir, out_name), fps=fps, crf=22)
        shutil.rmtree(d)

    seq("ka", 36, lambda t: coconut_frame(t * 0.72), 24, "kalapa-clip-a.mp4")
    seq("kb", 28, lambda t: coconut_frame(0.72 + t * 0.28, pour=True), 24, "kalapa-clip-b.mp4")
    seq("ks", 20, lambda t: story_frame(t), 12, "kalapa-story.mp4")


def main():
    os.makedirs(TMP, exist_ok=True)
    print("ombry")
    build_ombry()
    print("halven")
    build_halven()
    print("renn")
    build_renn()
    print("cordex")
    build_cordex()
    print("kalapa")
    build_kalapa()
    shutil.rmtree(TMP, ignore_errors=True)
    print("done")


if __name__ == "__main__":
    main()
