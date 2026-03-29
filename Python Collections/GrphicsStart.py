import tkinter as tk

# Create tkinter window and canvas
win = tk.Tk()
win.title("DDA Line Drawing Algorithm")
canvas = tk.Canvas(win, width=500, height=500, bg="white")
canvas.pack()

# Function to draw a pixel
def draw_pixel(x, y, color="black"):
    canvas.create_rectangle(x, y, x+1, y+1, outline=color, fill=color)

# DDA Line Drawing Function
def dda_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    steps = int(max(abs(dx), abs(dy)))  # Number of steps needed
    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1

    for _ in range(steps):
        draw_pixel(round(x), round(y))
        x += x_inc
        y += y_inc

# Example usage
dda_line(50, 50, 400, 300)

win.mainloop()
