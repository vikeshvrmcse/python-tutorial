import tkinter as tk

win = tk.Tk()
win.title("Animated Midpoint Circle Drawing")
canvas = tk.Canvas(win, width=600, height=600, bg="white")
canvas.pack()

def draw_pixel(x, y, color="black"):
    canvas.create_rectangle(x, y, x+1, y+1, outline=color, fill=color)

# Collect symmetric points of a circle
def get_circle_points(cx, cy, x, y):
    return [
        (cx + x, cy + y),
        (cx - x, cy + y),
        (cx + x, cy - y),
        (cx - x, cy - y),
        (cx + y, cy + x),
        (cx - y, cy + x),
        (cx + y, cy - x),
        (cx - y, cy - x)
    ]

def animated_midpoint_circle(cx, cy, radius, delay=10):
    points = []

    x = 0
    y = radius
    p = 1 - radius

    points.extend(get_circle_points(cx, cy, x, y))

    while x < y:
        x += 1
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1
        points.extend(get_circle_points(cx, cy, x, y))

    def draw_step(i=0):
        if i < len(points):
            x, y = points[i]
            draw_pixel(x, y)
            canvas.after(delay, draw_step, i + 1)

    draw_step()

animated_midpoint_circle(300, 300, 100, delay=5)

win.mainloop()
