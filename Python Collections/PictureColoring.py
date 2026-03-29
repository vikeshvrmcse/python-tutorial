import tkinter as tk
import math

win = tk.Tk()
win.title("2D Transformations with Animation")
canvas = tk.Canvas(win, width=600, height=400, bg="white")
canvas.pack()

# Initial triangle (polygon)
points = [200, 200, 250, 150, 300, 200]  # (x1, y1, x2, y2, x3, y3)
triangle = canvas.create_polygon(points, fill="lightblue", outline="blue", width=2)

colors = ["red", "orange", "yellow", "green", "cyan", "blue", "purple"]

# 2D Transformation Utilities
def translate(points, dx, dy):
    return [x + dx if i % 2 == 0 else x + dy for i, x in enumerate(points)]

def scale(points, sx, sy, cx=0, cy=0):
    scaled = []
    for i in range(0, len(points), 2):
        x = (points[i] - cx) * sx + cx
        y = (points[i+1] - cy) * sy + cy
        scaled.extend([x, y])
    return scaled

def rotate(points, angle_deg, cx=0, cy=0):
    angle = math.radians(angle_deg)
    rotated = []
    for i in range(0, len(points), 2):
        x, y = points[i] - cx, points[i+1] - cy
        new_x = x * math.cos(angle) - y * math.sin(angle) + cx
        new_y = x * math.sin(angle) + y * math.cos(angle) + cy
        rotated.extend([new_x, new_y])
    return rotated

# Animation: Move, rotate, color change
angle = 0
step = 0
def animate():
    global angle, step, points
    angle += 5
    step += 1

    # Transform (rotate around center)
    new_points = rotate(points, angle, 250, 200)
    new_points = translate(new_points, 1, 0)

    # Change color
    current_color = colors[step % len(colors)]

    # Update triangle
    canvas.coords(triangle, *new_points)
    canvas.itemconfig(triangle, fill=current_color)

    # Repeat
    canvas.after(100, animate)

animate()
win.mainloop()
