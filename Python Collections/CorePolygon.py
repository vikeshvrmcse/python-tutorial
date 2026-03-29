import tkinter as tk
import math

win = tk.Tk()
win.title("Animated Polygon")
canvas = tk.Canvas(win, width=600, height=400, bg="white")
canvas.pack()

def createPixel(x, y, color="black"):
    canvas.create_rectangle(x, y, x + 1, y + 1, outline=color, fill=color)

def bresenham_line(x0, y0, x1, y1):
    """Generates pixels along a line using Bresenham's algorithm"""
    pixels = []
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy

    while True:
        pixels.append((x0, y0))
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x0 += sx
        if e2 < dx:
            err += dx
            y0 += sy
    return pixels

def draw_regular_polygon(center_x, center_y, radius, sides):
    angle = 2 * math.pi / sides
    points = []
    for i in range(sides):
        x = center_x + radius * math.cos(i * angle)
        y = center_y + radius * math.sin(i * angle)
        points.append((round(x), round(y)))
    
    # Close the polygon
    points.append(points[0])
    
    # Draw each line with animation
    def draw_line_segment(i=0):
        if i < len(points) - 1:
            x0, y0 = points[i]
            x1, y1 = points[i + 1]
            line_pixels = bresenham_line(x0, y0, x1, y1)

            def draw_pixel(j=0):
                if j < len(line_pixels):
                    x, y = line_pixels[j]
                    createPixel(x, y)
                    canvas.after(1, draw_pixel, j + 1)
                else:
                    # Move to next segment after current one is done
                    canvas.after(10, draw_line_segment, i + 1)
            draw_pixel()

    draw_line_segment()

# Try with different sides
draw_regular_polygon(300, 200, 100, 3)

win.mainloop()
