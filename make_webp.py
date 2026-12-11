import os
from PIL import Image, ImageEnhance

src = "invite.jpeg"
dst = "invite.webp"
target_bytes = 60 * 1024

orig = Image.open(src).convert("RGBA")
w, h = orig.size
q = 85

for _ in range(40):
    resized = orig.resize((w, h), Image.Resampling.LANCZOS) if (w, h) != orig.size else orig.copy()
    im = ImageEnhance.Contrast(resized).enhance(1.06)
    im = ImageEnhance.Color(im).enhance(1.05)
    im = ImageEnhance.Sharpness(im).enhance(1.25)
    im.save(dst, "WEBP", quality=q, method=6)
    size = os.path.getsize(dst)
    if size <= target_bytes:
        break
    if q > 65:
        q -= 5
    else:
        w = max(100, int(w * 0.9))
        h = max(100, int(h * 0.9))

print(f"Final KB: {os.path.getsize(dst)/1024:.2f} | Size: {w}x{h} | Q: {q}")
