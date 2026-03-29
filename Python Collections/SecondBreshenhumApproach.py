import tkinter as tk

win = tk.Tk()
win.title("Animated Bresenham's Line Drawing")
canvas = tk.Canvas(win, width=600, height=400, bg="white")
canvas.pack()

def draw_pixel(x, y, color="black"):
    canvas.create_rectangle(x, y, x+1, y+1, outline=color, fill=color)


def bresenham_line(x1, y1, x2, y2,delay=10):
    points = []

    dx = x2 - x1
    dy = y2 - y1
    x, y = x1, y1

    # Step to move in x and y direction
    sx = 1 if dx > 0 else -1
    sy = 1 if dy > 0 else -1

    dx = abs(dx)
    dy = abs(dy)

    # Slope <= 1
    if dx > dy:
        p = 2 * dy - dx
        for _ in range(dx + 1):
            points.append((x, y))
            x += sx
            if p >= 0:
                y += sy
                p += 2 * (dy - dx)
            else:
                p += 2 * dy
    # Slope > 1
    else:
        p = 2 * dx - dy
        for _ in range(dy + 1):
            points.append((x, y))
            y += sy
            if p >= 0:
                x += sx
                p += 2 * (dx - dy)
            else:
                p += 2 * dx

    def draw_step(i=0):
        if i < len(points):
            x, y = points[i]
            draw_pixel(x, y)
            canvas.after(delay, draw_step, i + 1)

    draw_step()


bresenham_line(50, 50, 500, 300, delay=5)

win.mainloop()
