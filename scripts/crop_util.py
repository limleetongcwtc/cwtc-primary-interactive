# -*- coding: utf-8 -*-
"""Helper: crop regions from a scanned workbook page (coords given on a 1300px-wide view) into compact base64 WebP."""
import base64, io
from PIL import Image, ImageDraw, ImageFont


def crop_b64(path, box, view_w=1300, out_w=260, marks=None, quality=55):
    im = Image.open(path).convert("L")
    s = im.width / view_w
    l, t, r, b = [int(v * s) for v in box]
    c = im.crop((l, t, r, b))
    h = int(c.height * out_w / c.width)
    c = c.resize((out_w, h), Image.LANCZOS).convert("RGB")
    if marks:
        d = ImageDraw.Draw(c)
        k = out_w / ((r - l) / s)
        try:
            f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)
        except Exception:
            f = ImageFont.load_default()
        for label, (x, y) in marks:
            cx, cy = (x - box[0]) * k, (y - box[1]) * k
            d.ellipse((cx - 12, cy - 12, cx + 12, cy + 12), fill=(217, 119, 6), outline=(255, 255, 255), width=2)
            d.text((cx, cy), str(label), fill=(255, 255, 255), font=f, anchor="mm")
    buf = io.BytesIO()
    c.save(buf, "WEBP", quality=quality, method=6)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()
