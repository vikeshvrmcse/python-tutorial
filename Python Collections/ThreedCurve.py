import tkinter as tk

def bezier_curve(control_points, steps=100):
    def interpolate(p0, p1, t):
        return (p0[0] * (1 - t) + p1[0] * t, p0[1] * (1 - t) + p1[1] * t)

    def de_casteljau(points, t):
        while len(points) > 1:
            points = [interpolate(points[i], points[i + 1], t) for i in range(len(points) - 1)]
        return points[0]

    return [de_casteljau(control_points, t / steps) for t in range(steps + 1)]


# Animation setup
win = tk.Tk()
win.title("Bezier Curve Animation")
canvas = tk.Canvas(win, width=600, height=400, bg="white")
canvas.pack()

# Control Points
control_points = [(100, 300), (200, 100), (400, 300), (500, 100)]
# Draw control polygon
for i in range(len(control_points) - 1):
    canvas.create_line(*control_points[i], *control_points[i + 1], fill="gray", dash=(4, 2))

# Draw control points
for x, y in control_points:
    canvas.create_oval(x - 4, y - 4, x + 4, y + 4, fill="black")

curve_points = bezier_curve(control_points)
index = 0
line_segments = []

def animate_curve():
    global index
    if index < len(curve_points) - 1:
        p1 = curve_points[index]
        p2 = curve_points[index + 1]
        canvas.create_line(*p1, *p2, fill="red", width=2)
        index += 1
        canvas.after(20, animate_curve)

animate_curve()
win.mainloop()
