import tkinter as tk
import math

win = tk.Tk()
win.title("3D Wireframe Cube")
canvas = tk.Canvas(win, width=600, height=600, bg="white")
canvas.pack()

# 3D Cube vertices
cube_vertices = [
    [-1, -1, -1],
    [1, -1, -1],
    [1, 1, -1],
    [-1, 1, -1],
    [-1, -1, 1],
    [1, -1, 1],
    [1, 1, 1],
    [-1, 1, 1]
]

# Edges between vertices
cube_edges = [
    (0, 1), (1, 2), (2, 3), (3, 0),
    (4, 5), (5, 6), (6, 7), (7, 4),
    (0, 4), (1, 5), (2, 6), (3, 7)
]

# Projection
def project(x, y, z, scale=100, viewer_distance=4):
    factor = scale / (viewer_distance + z)
    x_proj = x * factor + 300
    y_proj = -y * factor + 300
    return (x_proj, y_proj)

# Rotation around X, Y, Z
def rotate(point, angleX, angleY, angleZ):
    x, y, z = point
    # X
    y, z = y * math.cos(angleX) - z * math.sin(angleX), y * math.sin(angleX) + z * math.cos(angleX)
    # Y
    x, z = x * math.cos(angleY) + z * math.sin(angleY), -x * math.sin(angleY) + z * math.cos(angleY)
    # Z
    x, y = x * math.cos(angleZ) - y * math.sin(angleZ), x * math.sin(angleZ) + y * math.cos(angleZ)
    return (x, y, z)

angleX = angleY = angleZ = 0
lines = []

def draw_cube():
    global angleX, angleY, angleZ, lines
    canvas.delete("all")

    angleX += 0.03
    angleY += 0.03
    angleZ += 0.01

    # Rotate and project all points
    projected_points = []
    for v in cube_vertices:
        rotated = rotate(v, angleX, angleY, angleZ)
        projected = project(*rotated)
        projected_points.append(projected)

    # Draw edges
    for edge in cube_edges:
        p1 = projected_points[edge[0]]
        p2 = projected_points[edge[1]]
        canvas.create_line(p1[0], p1[1], p2[0], p2[1], fill="blue", width=2)

    canvas.after(50, draw_cube)

draw_cube()

def bezier_curve(points, steps=100):
    def interpolate(p0, p1, t):
        return (p0[0] * (1 - t) + p1[0] * t, p0[1] * (1 - t) + p1[1] * t)
    
    def de_casteljau(pts, t):
        while len(pts) > 1:
            pts = [interpolate(pts[i], pts[i+1], t) for i in range(len(pts) - 1)]
        return pts[0]

    return [de_casteljau(points, t / steps) for t in range(steps + 1)]

# To use it:
points = [(50, 400), (200, 200), (400, 500), (550, 100)]
curve = bezier_curve(points)

for i in range(len(curve) - 1):
    canvas.create_line(*curve[i], *curve[i + 1], fill="red", width=2)

win.mainloop()
