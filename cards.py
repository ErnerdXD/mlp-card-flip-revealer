"""Memory Card Tracker
Watches a grid of face-down cards on screen. When a card turns face-up,
its picture is captured and kept so you can match pairs easily.
"""
import tkinter as tk, time, ctypes
import numpy as np
from mss import mss
from PIL import Image, ImageTk

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

ROWS, COLS = 2, 6          # change to match your grid (e.g. 2, 5)
N = ROWS * COLS
CHANGE_THRESHOLD = 15      # how different from face-down counts as "flipped"
MATCH_THRESHOLD = 18       # how similar two cards must be to count as a pair

box = {}
sel = tk.Tk()
sel.attributes("-fullscreen", True)
sel.attributes("-alpha", 0.3)
sel.attributes("-topmost", True)
cv = tk.Canvas(sel, cursor="cross", bg="gray")
cv.pack(fill="both", expand=True)
cv.create_text(600, 50, text="Drag a box over ALL face-down cards", fill="white", font=("Arial", 26))


def down(e):
    box["a"] = (e.x_root, e.y_root)
    box["r"] = cv.create_rectangle(e.x, e.y, e.x, e.y, outline="red", width=3)


def move(e):
    cv.coords(box["r"], box["a"][0], box["a"][1], e.x, e.y)


def up(e):
    box["b"] = (e.x_root, e.y_root)
    sel.destroy()


cv.bind("<ButtonPress-1>", down)
cv.bind("<B1-Motion>", move)
cv.bind("<ButtonRelease-1>", up)
sel.mainloop()

x0, x1 = sorted([box["a"][0], box["b"][0]])
y0, y1 = sorted([box["a"][1], box["b"][1]])
W = (x1 - x0) / COLS
H = (y1 - y0) / ROWS
sct = mss()


def grab():
    s = sct.grab({"left": x0, "top": y0, "width": x1 - x0, "height": y1 - y0})
    return Image.frombytes("RGB", s.size, s.bgra, "raw", "BGRX")


def slot(im, i):
    r, c = divmod(i, COLS)
    return im.crop((int(c * W), int(r * H), int((c + 1) * W), int((r + 1) * H)))


def small(im):
    return np.asarray(im.resize((32, 32)).convert("L"), float)


def diff(a, b):
    return abs(small(a) - small(b)).mean()


time.sleep(0.5)
base = [slot(grab(), i) for i in range(N)]
best = {}   # slot -> (score, image): clearest face-up capture
live = {}   # slot -> True while currently face-up
colors = ["red", "dodger blue", "green", "orange", "purple",
          "cyan", "magenta", "brown", "gold", "pink"]

root = tk.Tk()
root.title("Cards")
root.attributes("-topmost", True)
root.geometry("+0+0")
blank = ImageTk.PhotoImage(Image.new("RGB", (120, 170), "#c2188a"))
frame = tk.Frame(root)
frame.pack()
labels = []
for i in range(N):
    l = tk.Label(frame, text="#%d" % (i + 1), compound="top", bg="#c2188a",
                 fg="white", image=blank, padx=4, pady=4)
    l.grid(row=i // COLS, column=i % COLS, padx=3, pady=3)
    labels.append(l)


def refresh():
    keys = sorted(best)
    grp = {}
    k = 0
    for a in keys:
        if a in grp:
            continue
        for b in keys:
            if b > a and b not in grp and diff(best[a][1], best[b][1]) < MATCH_THRESHOLD:
                grp[a] = grp[b] = colors[k % len(colors)]
                k += 1
                break
    for i in range(N):
        l = labels[i]
        if i in best:
            im = best[i][1].copy()
            im.thumbnail((120, 170))
            ph = ImageTk.PhotoImage(im)
            l.config(image=ph, text="#%d%s" % (i + 1, "  (open)" if live.get(i) else ""),
                     bg=grp.get(i, "white"), fg="black")
            l.image = ph
        else:
            l.config(image=blank, text="#%d" % (i + 1), bg="#c2188a", fg="white")


def reset():
    best.clear()
    live.clear()
    base[:] = [slot(grab(), i) for i in range(N)]
    refresh()


tk.Button(root, text="Reset (all cards face down first)", command=reset).pack(fill="x")


def tick():
    im = grab()
    changed = False
    for i in range(N):
        s = slot(im, i)
        d = diff(s, base[i])
        up_now = d > CHANGE_THRESHOLD
        if up_now != live.get(i, False):
            live[i] = up_now
            changed = True
        if up_now and d > best.get(i, (0, None))[0]:
            best[i] = (d, s)
            changed = True
    if changed:
        refresh()
    root.after(100, tick)


tick()
root.mainloop()
