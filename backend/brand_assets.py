"""Brand assets - genera logo E y banner OG al arrancar."""
from __future__ import annotations

import os

def ensure_brand_assets(root_dir: str) -> None:
    assets = os.path.join(root_dir, "assets")
    os.makedirs(assets, exist_ok=True)
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        return

    logo_path = os.path.join(assets, "logo-e.png")
    fav_path = os.path.join(assets, "favicon-32.png")
    apple_path = os.path.join(assets, "apple-touch-icon.png")

    def make_e(size: int, path: str) -> None:
        if os.path.isfile(path) and os.path.getsize(path) > 200:
            return
        img = Image.new("RGB", (size, size), (250, 245, 235))
        draw = ImageDraw.Draw(img)
        margin = size * 0.22
        stroke = max(2, size // 10)
        gold = (201, 168, 108)
        x0, y0 = margin, margin
        x1, y1 = size - margin, size - margin
        mid_y = size * 0.48
        draw.rectangle([x0, y0, x0 + stroke * 1.2, y1], fill=gold)
        draw.rectangle([x0, y0, x1, y0 + stroke], fill=gold)
        draw.rectangle([x0, mid_y - stroke * 0.5, x0 + (x1 - x0) * 0.72, mid_y + stroke * 0.5], fill=gold)
        draw.rectangle([x0, y1 - stroke, x1, y1], fill=gold)
        img.save(path, "PNG", optimize=True)

    make_e(1024, logo_path)

    with Image.open(logo_path) as logo:
        for size, path in ((32, fav_path), (180, apple_path)):
            logo.resize((size, size), Image.Resampling.LANCZOS).save(path, "PNG", optimize=True)

    og_path = os.path.join(assets, "og-esencia.png")
    if os.path.isfile(og_path) and os.path.getsize(og_path) > 2000:
        return
    w, h = 1200, 630
    img = Image.new("RGB", (w, h), (250, 245, 235))
    draw = ImageDraw.Draw(img)
    gold = (201, 168, 108)
    dark = (40, 35, 30)
    draw.line([(w * 0.3, h * 0.55), (w * 0.7, h * 0.55)], fill=gold, width=2)
    try:
        font_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 96)
        font_sub = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 36)
    except Exception:
        try:
            font_title = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf", 96)
            font_sub = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf", 36)
        except Exception:
            font_title = ImageFont.load_default()
            font_sub = font_title
    title = "Esencia"
    bbox = draw.textbbox((0, 0), title, font=font_title)
    tw = bbox[2] - bbox[0]
    draw.text(((w - tw) / 2, h * 0.32), title, fill=gold, font=font_title)
    sub = "Perfumes"
    bbox = draw.textbbox((0, 0), sub, font=font_sub)
    sw = bbox[2] - bbox[0]
    draw.text(((w - sw) / 2, h * 0.58), sub, fill=dark, font=font_sub)
    img.save(og_path, "PNG", optimize=True)
