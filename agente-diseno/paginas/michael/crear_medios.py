"""Crea las imágenes locales en blanco y negro que se ven dentro de las letras."""
from pathlib import Path
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

DESTINO = Path(__file__).resolve().parent / "assets"
DESTINO.mkdir(parents=True, exist_ok=True)
random.seed(31)
np.random.seed(31)


def grano(imagen: Image.Image, fuerza: float = 18) -> Image.Image:
    datos = np.asarray(imagen.convert("L")).astype(np.float32)
    ruido = np.random.normal(0, fuerza, datos.shape)
    datos = np.clip(datos + ruido, 0, 255).astype(np.uint8)
    return Image.fromarray(datos, "L").convert("RGB")


def laboratorio(ancho=1920, alto=1080) -> Image.Image:
    img = Image.new("L", (ancho, alto), 12)
    d = ImageDraw.Draw(img)
    cx, cy = ancho * 0.5, alto * 0.48
    for i in range(18, 0, -1):
        t = i / 18
        x0 = cx - (ancho * 0.55) * t
        x1 = cx + (ancho * 0.55) * t
        y0 = cy - (alto * 0.55) * t
        y1 = cy + (alto * 0.62) * t
        tono = int(28 + (1 - t) * 150)
        d.rectangle([x0, y0, x1, y1], outline=tono, width=max(2, int(10 * t)))
        if i % 2 == 0:
            d.line([x0, y0, x0 + 40 * t, y0 + 30 * t], fill=tono + 20, width=3)
    for k in range(9):
        x = ancho * (0.12 + k * 0.095)
        d.rectangle([x, alto * 0.06, x + ancho * 0.045, alto * 0.085], fill=235)
    d.polygon([(0, alto), (ancho, alto), (cx + 180, cy + 120), (cx - 180, cy + 120)], fill=38)
    for k in range(14):
        y = cy + 120 + (alto - cy - 120) * (k / 14) ** 1.6
        d.line([(0, y + (alto - y) * 0.1), (ancho, y + (alto - y) * 0.1)], fill=70, width=2)
    for lado in (-1, 1):
        for k in range(5):
            x = cx + lado * (260 + k * 150)
            d.rectangle([x - 50, cy - 40 + k * 18, x + 50, alto * 0.78], fill=55 + k * 12, outline=150, width=3)
            d.rectangle([x - 30, cy + k * 18, x + 30, cy + 40 + k * 18], fill=210)
    luz = Image.new("L", (ancho, alto), 0)
    ld = ImageDraw.Draw(luz)
    ld.ellipse([cx - 420, cy - 260, cx + 420, cy + 300], fill=120)
    luz = luz.filter(ImageFilter.GaussianBlur(120))
    base = np.asarray(img).astype(np.float32) + np.asarray(luz).astype(np.float32) * 0.8
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "L")
    return grano(img.filter(ImageFilter.GaussianBlur(0.6)), 16)


def circuitos(ancho=1080, alto=1920) -> Image.Image:
    img = Image.new("L", (ancho, alto), 18)
    d = ImageDraw.Draw(img)
    for _ in range(90):
        x = random.randint(0, ancho)
        y = random.randint(0, alto)
        tono = random.randint(70, 210)
        puntos = [(x, y)]
        for _ in range(random.randint(2, 6)):
            if random.random() < 0.5:
                x += random.choice([-1, 1]) * random.randint(40, 220)
            else:
                y += random.choice([-1, 1]) * random.randint(40, 220)
            puntos.append((x, y))
        d.line(puntos, fill=tono, width=random.choice([3, 4, 6]))
        for px, py in (puntos[0], puntos[-1]):
            r = random.randint(6, 14)
            d.ellipse([px - r, py - r, px + r, py + r], outline=230, width=3)
    for _ in range(12):
        x = random.randint(80, ancho - 300)
        y = random.randint(80, alto - 300)
        w = random.randint(120, 260)
        d.rectangle([x, y, x + w, y + w], fill=48, outline=190, width=4)
        for p in range(0, w, 18):
            d.line([(x + p, y - 16), (x + p, y)], fill=170, width=4)
            d.line([(x + p, y + w), (x + p, y + w + 16)], fill=170, width=4)
        d.ellipse([x + 18, y + 18, x + 34, y + 34], fill=220)
    for _ in range(7):
        x = random.randint(40, ancho - 140)
        y = random.randint(40, alto - 500)
        d.rounded_rectangle([x, y, x + 90, y + 420], radius=40, outline=200, width=5)
        d.rectangle([x + 12, y + 250, x + 78, y + 405], fill=150)
        d.ellipse([x + 20, y + 40, x + 45, y + 70], fill=235)
    return grano(img.filter(ImageFilter.GaussianBlur(0.8)), 20)


def ciudad(ancho=1920, alto=1080) -> Image.Image:
    img = Image.new("L", (ancho, alto), 30)
    datos = np.zeros((alto, ancho), dtype=np.float32)
    for y in range(alto):
        datos[y, :] = 150 - 110 * (y / alto)
    img = Image.fromarray(datos.astype(np.uint8), "L")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 70, alto], fill=8)
    d.rectangle([ancho - 70, 0, ancho, alto], fill=8)
    d.rectangle([0, 0, ancho, 60], fill=8)
    d.rectangle([ancho * 0.49, 0, ancho * 0.51, alto], fill=10)
    d.rectangle([0, alto * 0.46, ancho, alto * 0.475], fill=10)
    x = 70
    while x < ancho - 70:
        w = random.randint(50, 150)
        h = random.randint(180, 620)
        top = alto * 0.78 - h
        tono = random.randint(18, 55)
        d.rectangle([x, top, x + w, alto * 0.8], fill=tono)
        if random.random() < 0.4:
            d.polygon([(x + w / 2, top - 90), (x + w / 2 - 4, top), (x + w / 2 + 4, top)], fill=tono)
        for wy in range(int(top) + 14, int(alto * 0.78), 22):
            for wx in range(x + 8, x + w - 8, 16):
                if random.random() < 0.35:
                    d.rectangle([wx, wy, wx + 7, wy + 11], fill=random.randint(120, 235))
        x += w + random.randint(4, 18)
    d.rectangle([70, alto * 0.8, ancho - 70, alto], fill=22)
    for k in range(8):
        y = alto * 0.82 + k * 28
        d.line([(90, y), (ancho - 90, y + random.randint(-6, 6))], fill=60 + k * 8, width=2)
    niebla = Image.new("L", (ancho, alto), 0)
    ImageDraw.Draw(niebla).rectangle([0, alto * 0.55, ancho, alto * 0.82], fill=60)
    niebla = niebla.filter(ImageFilter.GaussianBlur(60))
    base = np.asarray(img).astype(np.float32) + np.asarray(niebla).astype(np.float32) * 0.35
    return grano(Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "L"), 14)


def figura(ancho=1200, alto=1600) -> Image.Image:
    fondo = ciudad(ancho, alto).convert("L").filter(ImageFilter.GaussianBlur(7))
    datos = np.asarray(fondo).astype(np.float32) * 0.45
    img = Image.fromarray(datos.astype(np.uint8), "L")
    d = ImageDraw.Draw(img)
    cx = ancho * 0.5
    d.ellipse([cx - 105, 300, cx + 105, 540], fill=26)
    d.polygon([(cx - 70, 500), (cx + 70, 500), (cx + 80, 600), (cx - 80, 600)], fill=24)
    d.polygon([
        (cx - 330, 1500), (cx - 300, 760), (cx - 190, 610), (cx - 60, 570),
        (cx + 60, 570), (cx + 190, 610), (cx + 300, 760), (cx + 330, 1500),
    ], fill=205)
    d.polygon([(cx - 55, 590), (cx + 55, 590), (cx + 30, 1050), (cx, 1120), (cx - 30, 1050)], fill=40)
    d.line([(cx - 190, 640), (cx - 120, 1150)], fill=120, width=6)
    d.line([(cx + 190, 640), (cx + 120, 1150)], fill=120, width=6)
    d.polygon([(cx - 330, 1500), (cx - 300, 900), (cx - 230, 1500)], fill=170)
    d.polygon([(cx + 330, 1500), (cx + 300, 900), (cx + 230, 1500)], fill=170)
    halo = Image.new("L", (ancho, alto), 0)
    ImageDraw.Draw(halo).ellipse([cx - 420, 180, cx + 420, 1300], fill=90)
    halo = halo.filter(ImageFilter.GaussianBlur(140))
    mascara = Image.new("L", (ancho, alto), 0)
    ImageDraw.Draw(mascara).polygon([
        (cx - 330, 1500), (cx - 300, 760), (cx - 190, 610), (cx - 60, 570),
        (cx + 60, 570), (cx + 190, 610), (cx + 300, 760), (cx + 330, 1500),
    ], fill=255)
    base = np.asarray(img).astype(np.float32)
    luz = np.asarray(halo).astype(np.float32)
    fuera = np.asarray(mascara) == 0
    base[fuera] = np.clip(base[fuera] + luz[fuera], 0, 255)
    img = Image.fromarray(base.astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(1.2))
    return grano(img, 18)


if __name__ == "__main__":
    laboratorio().save(DESTINO / "laboratorio.jpg", quality=88)
    circuitos().save(DESTINO / "circuitos.jpg", quality=88)
    ciudad().save(DESTINO / "ciudad.jpg", quality=88)
    figura().save(DESTINO / "figura.jpg", quality=88)
    laboratorio().resize((1280, 720)).save(DESTINO / "hero-poster.jpg", quality=86)
    print("medios listos")
