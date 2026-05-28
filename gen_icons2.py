from PIL import Image, ImageDraw
import math, os

os.makedirs('/home/claude/gudang2/icons', exist_ok=True)

def make_corn_icon(size):
    img = Image.new('RGBA', (size, size), (0,0,0,0))
    d = ImageDraw.Draw(img)
    s = size

    # Background - dark navy rounded rect
    r = s // 5
    d.rounded_rectangle([0,0,s,s], radius=r, fill=(15,23,42))

    # === Draw corn ===
    cx = s * 0.5
    # Corn body (golden ellipse)
    bw = s * 0.28
    bh = s * 0.48
    bx = cx - bw/2
    by = s * 0.18
    d.ellipse([bx, by, bx+bw*2, by+bh*2], fill=(245,158,11))

    # Corn body overlay (amber gradient effect via darker ellipse)
    d.ellipse([bx+bw*0.15, by+bh*0.1, bx+bw*2-bw*0.15, by+bh*2-bh*0.05], fill=(251,191,36))

    # Kernel rows (darker dots on corn)
    kernel_color = (217,119,6)
    rows = 6
    cols = 4
    for row in range(rows):
        for col in range(cols):
            kx = bx + bw*0.3 + col * (bw*2 - bw*0.6) / (cols-1)
            ky = by + bh*0.3 + row * (bh*2 - bh*0.5) / (rows-1)
            kr = s * 0.025
            d.ellipse([kx-kr, ky-kr, kx+kr, ky+kr], fill=kernel_color)

    # Husk leaves (green)
    leaf_color = (22,163,74)
    # Left leaf
    d.polygon([
        (cx - bw*0.3, by + bh*1.5),
        (cx - bw*1.4, by + bh*1.9),
        (cx - bw*0.5, by + bh*2.2),
        (cx, by + bh*1.8),
    ], fill=leaf_color)
    # Right leaf
    d.polygon([
        (cx + bw*0.3, by + bh*1.5),
        (cx + bw*1.4, by + bh*1.9),
        (cx + bw*0.5, by + bh*2.2),
        (cx, by + bh*1.8),
    ], fill=leaf_color)
    # Center stem nub
    d.ellipse([cx-bw*0.15, by+bh*1.9, cx+bw*0.15, by+bh*2.1], fill=(21,128,61))

    # Top silk (light yellow lines)
    silk_color = (253,224,71)
    stem_top = (cx, by)
    for i in range(5):
        angle = -60 + i * 30
        rad = math.radians(angle)
        ex = cx + math.cos(rad) * s*0.15
        ey = by - math.sin(rad) * s*0.12
        d.line([cx, by, ex, ey], fill=silk_color, width=max(1, s//80))

    img.save(f'/home/claude/gudang2/icons/icon-{size}x{size}.png')

sizes = [72, 96, 128, 144, 152, 192, 384, 512]
for sz in sizes:
    make_corn_icon(sz)
    print(f'✓ icon-{sz}x{sz}.png')

print("All icons generated!")
