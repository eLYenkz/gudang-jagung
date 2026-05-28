from PIL import Image, ImageDraw, ImageFont
import os

sizes = [72, 96, 128, 144, 152, 192, 384, 512]

os.makedirs('/home/claude/gudang2/icons', exist_ok=True)

def make_icon(size):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Background rounded rect
    radius = size // 5
    bg_color = (15, 23, 42)  # dark navy
    draw.rounded_rectangle([0, 0, size, size], radius=radius, fill=bg_color)

    # Corn emoji via text
    font_size = int(size * 0.60)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", font_size)
    except:
        font = ImageFont.load_default()

    emoji = "🌽"
    # Use textbbox for centering
    try:
        bbox = draw.textbbox((0, 0), emoji, font=font)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        x = (size - tw) // 2 - bbox[0]
        y = (size - th) // 2 - bbox[1]
        y = int(size * 0.08)  # slight top offset looks better
        draw.text((x, y), emoji, font=font, embedded_color=True)
    except:
        draw.text((size//4, size//8), emoji, font=font)

    img.save(f'/home/claude/gudang2/icons/icon-{size}x{size}.png')
    print(f'Generated {size}x{size}')

for s in sizes:
    make_icon(s)

print("All icons done!")
