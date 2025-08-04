import os
import tkinter as tk
from PIL import Image, ImageTk, ImageEnhance, ImageFilter
import math
import winsound
import random

folder = os.path.dirname(__file__)
logo_file = None
for f in os.listdir(folder):
    if f.lower().startswith("logo") and f.lower().endswith((".png", ".jpg", ".jpeg")):
        logo_file = os.path.join(folder, f)
        break

if not logo_file:
    raise FileNotFoundError("⚠️ Tidak ada file logo ditemukan!")

logo_img = Image.open(logo_file).convert("RGBA")

WIDTH, HEIGHT = 800, 600
root = tk.Tk()
root.title("EthOS")
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, highlightthickness=0, bg="black")
canvas.pack()

# === BACKGROUND TILE ===
tile_w, tile_h = 100, 100
bg = Image.new("RGBA", (WIDTH * 2, HEIGHT * 2), (0, 0, 0, 255))
logo_tile = logo_img.resize((tile_w, tile_h), Image.LANCZOS)
for x in range(0, WIDTH * 2, tile_w):
    for y in range(0, HEIGHT * 2, tile_h):
        bg.paste(logo_tile, (x, y), logo_tile)
bg_tk = ImageTk.PhotoImage(bg)
bg_img = canvas.create_image(0, 0, image=bg_tk, anchor="nw")

# === LOGO TENGAH + GLOW ===
angle = 0
logo_size = 200
logo_center = logo_img.resize((logo_size, logo_size), Image.LANCZOS)
glow = logo_center.filter(ImageFilter.GaussianBlur(5))
glow = ImageEnhance.Brightness(glow).enhance(2.5)
glow = glow.resize((240, 240), Image.LANCZOS)
glow_tk = ImageTk.PhotoImage(glow)
glow_item = canvas.create_image(WIDTH // 2, HEIGHT // 2, image=glow_tk)
logo_center_tk = ImageTk.PhotoImage(logo_center)
logo_item = canvas.create_image(WIDTH // 2, HEIGHT // 2, image=logo_center_tk)

# === TEKS ATAS ===
text_top = "WHEN CODE FOR ME SIRR"
char_width = 20
total_width = len(text_top) * char_width
start_x = WIDTH // 2 - total_width // 2
y_top = 50
top_items = []
for i, char in enumerate(text_top):
    shadow = canvas.create_text(start_x + i * char_width + 2, y_top + 2, text="", fill="black", font=("Courier", 28, "bold"), anchor="nw")
    main = canvas.create_text(start_x + i * char_width, y_top, text="", fill="white", font=("Courier", 28, "bold"), anchor="nw")
    top_items.append((main, shadow))

# === TEKS BAWAH ===
text_bottom = "@Ethereum_OS"
char_width_btm = 22
total_width_btm = len(text_bottom) * char_width_btm
start_x_btm = WIDTH // 2 - total_width_btm // 2
y_btm = HEIGHT - 80
bottom_items = []
for i, char in enumerate(text_bottom):
    shadow = canvas.create_text(start_x_btm + i * char_width_btm + 2, y_btm + 2, text="", fill="black", font=("Courier", 30, "bold"), anchor="nw")
    main = canvas.create_text(start_x_btm + i * char_width_btm, y_btm, text="", fill="white", font=("Courier", 30, "bold"), anchor="nw")
    bottom_items.append((main, shadow))

# === SUARA KLASIK MESIN KETIK ===
classic_freqs = [880, 660, 720, 850, 900, 820, 870]

def type_writer(i=0, j=0, step="typing"):
    if step == "typing":
        if i < len(text_top):
            canvas.itemconfig(top_items[i][0], text=text_top[i])
            canvas.itemconfig(top_items[i][1], text=text_top[i])
            winsound.Beep(classic_freqs[i % len(classic_freqs)], 70)
            root.after(80, type_writer, i + 1, j, "typing")
        elif j < len(text_bottom):
            canvas.itemconfig(bottom_items[j][0], text=text_bottom[j])
            canvas.itemconfig(bottom_items[j][1], text=text_bottom[j])
            winsound.Beep(classic_freqs[j % len(classic_freqs)], 70)
            root.after(80, type_writer, i, j + 1, "typing")
        else:
            root.after(3000, type_writer, 0, 0, "clearing")
    elif step == "clearing":
        for main, shadow in top_items:
            canvas.itemconfig(main, text="")
            canvas.itemconfig(shadow, text="")
        for main, shadow in bottom_items:
            canvas.itemconfig(main, text="")
            canvas.itemconfig(shadow, text="")
        root.after(600, type_writer, 0, 0, "typing")

# === BACKGROUND BERGERAK BOLAK-BALIK ===
bg_x_phase = 0
bg_y_phase = 0
def move_bg():
    global bg_x_phase, bg_y_phase
    bg_x_phase += 0.05
    bg_y_phase += 0.04
    offset_x = int(math.sin(bg_x_phase) * tile_w // 2)
    offset_y = int(math.cos(bg_y_phase) * tile_h // 2)
    canvas.coords(bg_img, -offset_x, -offset_y)
    root.after(50, move_bg)

# === LOGO ROTASI DI TEMPAT + GLITCH ===
def animate_logo():
    global angle, logo_center_tk, logo_item, glow_tk, glow_item
    angle = (angle + 3) % 360
    rotated_logo = logo_center.rotate(angle, expand=True)

    if random.random() < 0.03:
        offset_x = random.randint(-5, 5)
        offset_y = random.randint(-5, 5)
        rotated_logo = rotated_logo.transform(
            rotated_logo.size, Image.AFFINE, (1, 0, offset_x, 0, 1, offset_y))

    logo_center_tk = ImageTk.PhotoImage(rotated_logo)
    canvas.itemconfig(logo_item, image=logo_center_tk)
    canvas.coords(logo_item, WIDTH // 2, HEIGHT // 2)
    canvas.coords(glow_item, WIDTH // 2, HEIGHT // 2)

    root.after(50, animate_logo)

# === MULAI SEMUA ANIMASI ===
move_bg()
animate_logo()
type_writer()
root.mainloop()
