import tkinter as tk

win = tk.Tk()
win.title("Animated Circle")
canvas = tk.Canvas(win, width=500, height=300, bg="white")
canvas.pack()

circle = canvas.create_oval(50, 100, 100, 150, fill="red")

# Animate function
def move_circle():
    if circle 
    canvas.move(circle, 5, 0)  # Move 5 pixels right
    canvas.after(50, move_circle)  # Call again every 50ms

move_circle()
win.mainloop()
