from tkinter import*
tk=Tk()
win_width, win_height=500,400
canvas=Canvas(tk,width=win_width,height=win_height)
canvas.pack()

class Ball:
    def __init__(self,size,color):
        self.ball=canvas.create_oval(0,0,size,size,fill=color)
        self.speedx=4
        self.speedy=4
        self.movement()
    def movement(self):
        canvas.move(self.ball, self.speedx, self.speedy)
        x1,y1,x2,y2=canvas.coords(self.ball)
        if x2>=win_width or x1<=0:
            self.speedx*=-1
        if y2>=win_height or y1<=0:
            self.speedy*=-1
            
        tk.after(50,self.movement)
ball=Ball(100,'brown')
tk.mainloop()