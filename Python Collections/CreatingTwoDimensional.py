import tkinter as tk


win = tk.Tk()
win.title("2D Shapes")
canvas = tk.Canvas(win, width=600, height=400, bg="white")
canvas.pack()

rectangle=canvas.create_rectangle(50, 50, 200, 150, fill="lightblue", outline="blue", width=3)
oval=canvas.create_oval(250, 0, 350, 150, fill="lightgreen", outline="green", width=3)
line=canvas.create_line(50, 200, 200, 300, fill="red", width=4)
polygon=canvas.create_polygon(300, 200, 370, 280, 230, 280, fill="orange", outline="darkorange", width=2)

# def move_obj():
#     canvas.move(line,4,0)
#     canvas.after(50,move_obj)
# move_obj()

def move_line():
    canvas.move(line,4,0)
    canvas.after(50,move_line)
def move_rectangle():
    canvas.move(rectangle,4,0)
    canvas.after(50,move_rectangle)
def move_oval():
    canvas.move(oval,4,0)
    canvas.after(50,move_oval)
def move_polygon():
    canvas.move(polygon,4,0)
    canvas.after(50,move_polygon)

# move_line()
# move_oval()
# move_polygon()
# move_rectangle()

canvas.create_arc(400, 50, 550, 150, start=0, extent=180, fill="violet", outline="purple", width=3)

win.mainloop()
