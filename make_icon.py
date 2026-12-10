"""Generate assets/git_battle.ico (8-bit pixel art: two crossed swords)."""
from PIL import Image

N = 16
PAL = {
    "K": (27, 27, 47), "O": (60, 60, 100),          # bg, bg border
    "G": (255, 204, 51), "H": (160, 82, 45),        # guard, handle
    "g": (57, 211, 83), "d": (30, 140, 55),         # green blade (you)
    "p": (255, 105, 180), "q": (190, 50, 120),      # pink blade (rival)
    "W": (255, 255, 255), "Y": (255, 240, 120),     # sparkle
}
grid = [["." for _ in range(N)] for _ in range(N)]

def put(x, y, c):
    if 0 <= x < N and 0 <= y < N:
        grid[y][x] = c

# background rounded square
for y in range(N):
    for x in range(N):
        corner = (x in (0, 15) and y in (0, 15))
        if not corner:
            edge = x in (0, 15) or y in (0, 15) or (x, y) in {(1,1),(14,1),(1,14),(14,14)}
            put(x, y, "O" if edge else "K")

def sword(mirror, blade, shade):
    m = (lambda x: 15 - x) if mirror else (lambda x: x)
    for i in range(2, 10):
        put(m(i), i, blade)
        put(m(i + 1), i, shade)
    put(m(2), 2, "W")                      # tip shine
    for p in [(9, 11), (10, 10), (11, 9), (10, 11), (11, 10)]:
        put(m(p[0]), p[1], "G")            # guard
    put(m(11), 11, "H"); put(m(12), 12, "H")
    put(m(13), 13, "G")                    # pommel

sword(True, "p", "q")
sword(False, "g", "d")
for x, y in [(7, 2), (8, 13), (13, 7), (2, 8)]:
    put(x, y, "Y")
put(7, 7, "W"); put(8, 8, "W"); put(7, 8, "Y"); put(8, 7, "Y")  # clash spark

img = Image.new("RGBA", (N, N))
for y in range(N):
    for x in range(N):
        c = grid[y][x]
        img.putpixel((x, y), PAL[c] + (255,) if c in PAL else (0, 0, 0, 0))

big = img.resize((256, 256), Image.NEAREST)
big.save("assets/git_battle.png")
big.save("assets/git_battle.ico", sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
