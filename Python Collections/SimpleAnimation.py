import tkinter as tk
import math

win = tk.Tk()
win.title("2D Transformation Animation")

canvas = tk.Canvas(win, width=600, height=400, bg='white')
canvas.pack()

# Initial triangle points (x, y)
triangle = [(100, 200), (150, 100), (200, 200)]
angle = 0
dx, dy = 2, 0  # Translation speed

def rotate_point(px, py, cx, cy, angle_rad):
    # Rotate point (px, py) around center (cx, cy)
    sin_a = math.sin(angle_rad)
    cos_a = math.cos(angle_rad)

    px -= cx
    py -= cy

    x_new = px * cos_a - py * sin_a
    y_new = px * sin_a + py * cos_a

    return (x_new + cx, y_new + cy)

def transform():
    global triangle, angle

    # Clear previous shape
    canvas.delete("all")

    # Calculate center of triangle for rotation
    cx = sum(p[0] for p in triangle) / 3
    cy = sum(p[1] for p in triangle) / 3

    # Rotate and translate
    angle += 0.05
    new_points = [rotate_point(x, y, cx, cy, angle) for x, y in triangle]
    new_points = [(x + dx, y + dy) for x, y in new_points]  # Translation

    # Update triangle points for next frame
    triangle[:] = new_points

    # Draw triangle
    canvas.create_polygon(new_points, fill="skyblue", outline="black")

    # Loop the animation
    canvas.after(50, transform)

transform()
win.mainloop()
