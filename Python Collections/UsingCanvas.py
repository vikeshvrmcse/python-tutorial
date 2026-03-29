import tkinter as tk

win = tk.Tk()
win.title("Animated DDA Line Drawing")
canvas = tk.Canvas(win, width=600, height=400, bg="white")
canvas.pack()

def draw_pixel(x, y, color="black"):
    canvas.create_rectangle(x, y, x+100, y+100, outline=color, fill=color)


def animated_dda(x1, y1, x2, y2, delay=10):
    dx = x2 - x1
    dy = y2 - y1
    steps = int(max(abs(dx), abs(dy)))
    x_inc = dx / steps
    y_inc = dy / steps

    points = []

    x, y = x1, y1
    for _ in range(steps + 1):
        points.append((round(x), round(y)))
        x += x_inc
        y += y_inc

    def draw_step(i=0):
        if i < len(points):
            x, y = points[i]
            draw_pixel(x, y)
            canvas.after(delay, draw_step, i + 1)

    draw_step()

animated_dda(50, 100, 500, 300)
win.mainloop()
