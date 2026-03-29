import tkinter as tk

# Setup tkinter window
win = tk.Tk()
win.title("Midpoint Ellipse Drawing Algorithm")
canvas = tk.Canvas(win, width=600, height=600, bg="white")
canvas.pack()

# Draw a pixel
def draw_pixel(x, y, color="black"):
    canvas.create_rectangle(x, y, x+1, y+1, outline=color, fill=color)

# Get 4-way symmetric points
def get_ellipse_points(cx, cy, x, y):
    return [
        (cx + x, cy + y),
        (cx - x, cy + y),
        (cx + x, cy - y),
        (cx - x, cy - y)
    ]

# Midpoint Ellipse Algorithm with Animation
def animated_midpoint_ellipse(cx, cy, rx, ry, delay=5):
    points = []
    
    x = 0
    y = ry
    rx2 = rx * rx
    ry2 = ry * ry
    two_rx2 = 2 * rx2
    two_ry2 = 2 * ry2

    # Initial decision parameter for region 1
    p1 = ry2 - (rx2 * ry) + (0.25 * rx2)
    dx = 0
    dy = two_rx2 * y

    # Region 1 (slope < 1)
    while dx < dy:
        points.extend(get_ellipse_points(cx, cy, x, y))
        x += 1
        dx += two_ry2
        if p1 < 0:
            p1 += ry2 + dx
        else:
            y -= 1
            dy -= two_rx2
            p1 += ry2 + dx - dy

    # Initial decision parameter for region 2
    p2 = ry2 * (x + 0.5)**2 + rx2 * (y - 1)**2 - rx2 * ry2

    # Region 2 (slope ≥ 1)
    while y >= 0:
        points.extend(get_ellipse_points(cx, cy, x, y))
        y -= 1
        dy -= two_rx2
        if p2 > 0:
            p2 += rx2 - dy
        else:
            x += 1
            dx += two_ry2
            p2 += rx2 - dy + dx

    # Animate drawing
    def draw_step(i=0):
        if i < len(points):
            x, y = points[i]
            draw_pixel(x, y)
            canvas.after(delay, draw_step, i + 1)

    draw_step()

# Example: Draw ellipse at center with radii
animated_midpoint_ellipse(300, 300, 150, 100, delay=2)

win.mainloop()
