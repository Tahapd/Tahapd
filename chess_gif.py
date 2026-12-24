import json, os, sys, urllib.request
from PIL import Image, ImageDraw, ImageFont

USER = "hatamitaha"
W, H, S = 480, 140, 2  # S: supersampling

def rating():
    if len(sys.argv) > 1:  # preview: python chess_gif.py 1234
        return int(sys.argv[1])
    req = urllib.request.Request(f"https://api.chess.com/pub/player/{USER}/stats",
                                 headers={"User-Agent": f"github-readme-gif (username: {USER})"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["chess_rapid"]["last"]["rating"]

def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/" + name, size * S)

def frame(value, t):
    im = Image.new("RGB", (W * S, H * S), "#0d1117")
    d = ImageDraw.Draw(im)
    box = lambda *v: [x * S for x in v]
    d.rounded_rectangle(box(2, 2, W - 2, H - 2), 18 * S, outline="#30363d", width=2 * S)
    bob = [0, -2, -4, -5, -4, -2][int(t * 12) % 6]
    d.text((66 * S, (70 + bob) * S), "♞", font=font(76), fill="#81b64c", anchor="mm")
    d.text((132 * S, 40 * S), "CHESS.COM  RAPID", font=font(14), fill="#8b949e", anchor="lm")
    d.text((132 * S, 80 * S), str(value), font=font(46), fill="#ffffff", anchor="lm")
    d.text((132 * S, 117 * S), "@" + USER, font=font(12, False), fill="#8b949e", anchor="lm")
    for i in range(8):  # mini board
        x, y = 370 + (i % 4) * 22, 48 + (i // 4) * 22
        lit = (i % 4 + i // 4) % 2 == 0
        d.rectangle(box(x, y, x + 22, y + 22), fill="#81b64c" if lit else "#21262d")
    x = 20 + t * (W - 100)  # moving light on the bottom edge
    d.line(box(x, H - 3, x + 60, H - 3), fill="#81b64c", width=3 * S)
    return im.resize((W, H), Image.LANCZOS)

target, N = rating(), 36
frames = [frame(round(target * (1 - (1 - min(i / 24, 1)) ** 3)), i / (N - 1)) for i in range(N)]
os.makedirs("assets", exist_ok=True)
frames[0].save("assets/chess.gif", save_all=True, append_images=frames[1:],
               duration=[70] * (N - 1) + [2500], loop=0, optimize=True)
