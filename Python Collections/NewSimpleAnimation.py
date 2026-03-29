import tkinter as tk

root = tk.Tk()
root.title("Simple Animation")
canvas = tk.Canvas(root, width=400, height=200, bg='white')
canvas.pack()

rect = canvas.create_rectangle(10, 80, 60, 130, fill='blue')

def move():
    canvas.move(rect, 2, 0)  # Move 2 pixels right
    if canvas.coords(rect)[2] < 400:
        root.after(20, move)  # Call again after 20 ms

move()
root.mainloop()
