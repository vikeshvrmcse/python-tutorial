import tkinter as tk

# Setup tkinter window
win = tk.Tk()
win.title("Animated Bresenham Circle Drawing")
canvas = tk.Canvas(win, width=600, height=600, bg="white")
canvas.pack()

# Draw a pixel (tiny rectangle)
def draw_pixel(x, y, color="black"):
    canvas.create_rectangle(x, y, x+1, y+1, outline=color, fill=color)

# Return all 8 symmetric circle points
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

# Animated Bresenham Circle Drawing
def animated_bresenham_circle(cx, cy, radius, delay=10):
    x = 0
    y = radius
    d = 3 - 2 * radius

    points = get_circle_points(cx, cy, x, y)

    while x <= y:
        x += 1
        if d < 0:
            d += 4 * x + 6
        else:
            y -= 1
            d += 4 * (x - y) + 10
        points.extend(get_circle_points(cx, cy, x, y))

    # Animate drawing points one-by-one
    def draw_step(i=0):
        if i < len(points):
            x, y = points[i]
            draw_pixel(x, y)
            canvas.after(delay, draw_step, i + 1)

    draw_step()

# Example usage
animated_bresenham_circle(300, 300, 100, delay=5)

win.mainloop()
