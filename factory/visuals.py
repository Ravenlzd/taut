from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import textwrap, random

PALETTES = [
    ((15, 18, 38), (91, 48, 130)),
    ((9, 36, 48), (22, 111, 117)),
    ((44, 18, 35), (143, 49, 77)),
    ((23, 30, 48), (65, 87, 125))
]

def font(size):
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
    ]
    for item in candidates:
        try:
            return ImageFont.truetype(item, size)
        except OSError:
            pass
    return ImageFont.load_default()

def make_scene(text, index, destination: Path, width, height):
    top, bottom = PALETTES[index % len(PALETTES)]
    im = Image.new("RGB", (width, height))
    pix = im.load()
    for y in range(height):
        t = y / max(1, height - 1)
        color = tuple(int(top[i]*(1-t) + bottom[i]*t) for i in range(3))
        for x in range(width):
            pix[x, y] = color
    draw = ImageDraw.Draw(im, "RGBA")
    random.seed(index * 31 + len(text))
    for _ in range(10):
        x, y, r = random.randint(-100,width), random.randint(-100,height), random.randint(70,230)
        draw.ellipse((x-r,y-r,x+r,y+r), outline=(255,255,255,28), width=4)
    draw.rounded_rectangle((65,150,width-65,235), radius=25, fill=(255,255,255,24))
    draw.text((100,177), f"THE DAILY SCROLL  /  {index+1:02d}",
              font=font(30), fill=(255,255,255,225))
    f = font(64)
    lines = textwrap.wrap(text, width=22)[:5]
    y = (height-len(lines)*88)//2
    for line in lines:
        box = draw.textbbox((0,0), line, font=f, stroke_width=2)
        x = (width-(box[2]-box[0]))//2
        draw.text((x+3,y+5), line, font=f, fill=(0,0,0,120), stroke_width=3,
                  stroke_fill=(0,0,0,90))
        draw.text((x,y), line, font=f, fill="white", stroke_width=1,
                  stroke_fill=(255,255,255,40))
        y += 88
    draw.rounded_rectangle((65,height-235,width-65,height-140), radius=22,
                           fill=(0,0,0,80))
    draw.text((100,height-205), "FOLLOW FOR THE NEXT ONE",
              font=font(27), fill=(255,255,255,230))
    im.save(destination)
