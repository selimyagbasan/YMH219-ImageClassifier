# Sentetik şekil veri setini üretir (daire, kare, ucgen).
import math, os, random
from PIL import Image, ImageDraw

random.seed(219)
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dataset")

def draw(shape):
    bg = tuple(random.randint(190, 255) for _ in range(3))
    fg = tuple(random.randint(0, 150) for _ in range(3))
    img = Image.new("RGB", (224, 224), bg)
    d = ImageDraw.Draw(img)
    r, x, y = random.randint(40, 80), random.randint(85, 139), random.randint(85, 139)
    if shape == "daire":
        d.ellipse((x - r, y - r, x + r, y + r), fill=fg)
    else:
        n = 4 if shape == "kare" else 3
        a = random.uniform(0, 2 * math.pi)
        d.polygon([(x + r * math.cos(a + 2 * math.pi * i / n),
                    y + r * math.sin(a + 2 * math.pi * i / n)) for i in range(n)], fill=fg)
    return img

for shape in ("daire", "kare", "ucgen"):
    os.makedirs(f"{root}/train/{shape}", exist_ok=True)
    os.makedirs(f"{root}/test", exist_ok=True)
    for i in range(80):
        draw(shape).save(f"{root}/train/{shape}/{shape}_{i:02}.png")
    for i in range(4):
        draw(shape).save(f"{root}/test/{shape}_test{i}.png")
