import tkinter as tk

# Set up tkinter window
win = tk.Tk()
win.title("Animated Bresenham's Line Drawing")
canvas = tk.Canvas(win, width=600, height=400, bg="white")
canvas.pack()

# Draw one "pixel"
def draw_pixel(x, y, color="black"):
    canvas.create_rectangle(x, y, x+1, y+1, outline=color, fill=color)

# Animated Bresenham’s Line Drawing
def animated_bresenham(x1, y1, x2, y2, delay=10):
    points = []

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    x, y = x1, y1
    sx = 1 if x2 > x1 else -1
    sy = 1 if y2 > y1 else -1

    if dx > dy:
        err = dx // 2
        while x != x2:
            points.append((x, y))
            x += sx
            err -= dy
            if err < 0:
                y += sy
                err += dx
    else:
        err = dy // 2
        while y != y2:
            points.append((x, y))
            y += sy
            err -= dx
            if err < 0:
                x += sx
                err += dy
    points.append((x2, y2))  # Include last point

    def draw_step(i=0):
        if i < len(points):
            x, y = points[i]
            draw_pixel(x, y)
            canvas.after(delay, draw_step, i + 1)

    draw_step()

# Example usage
animated_bresenham(50, 50, 500, 300, delay=5)

win.mainloop()
