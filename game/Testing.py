from tkinter import *

win = Tk()
win.title("Smooth Bouncing Balls")
canvas = Canvas(win, bg='pink')
canvas.pack(fill=BOTH, expand=True)

# Globals to track the current canvas size
canvas_width = win.winfo_screenwidth()
canvas_height = win.winfo_screenheight()

# Update canvas size dynamically
def resize_canvas(event):
    global canvas_width, canvas_height
    canvas_width = event.width
    canvas_height = event.height
    canvas.config(width=canvas_width, height=canvas_height)

win.bind('<Configure>', resize_canvas)

class Ball:
    def __init__(self, size, color, speedx, speedy):
        self.ball = canvas.create_oval(0, 0, size, size, fill=color)
        self.speedx = speedx
        self.speedy = speedy
        self.bounceAnimation()

    def bounceAnimation(self):
        canvas.move(self.ball, self.speedx, self.speedy)
        x1, y1, x2, y2 = canvas.coords(self.ball)

        # Use updated global canvas_width, canvas_height
        if x2 >= canvas_width or x1 <= 0:
            self.speedx *= -1
        if y2 >= canvas_height or y1 <= 0:
            self.speedy *= -1

        canvas.after(10, self.bounceAnimation)

def ellipse(cx,cy, rx,ry):
    pass

# Create multiple balls
Ball(20, 'red', 3, 2)
Ball(30, 'blue', 2, 4)
Ball(25, 'green', 5, 3)
Ball(35, 'orange', 4, 6)
Ball(15, 'purple', 6, 5)

win.mainloop()
