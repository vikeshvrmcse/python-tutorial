import tkinter as tk

WIDTH = 400
HEIGHT = 400
SEG_SIZE = 20
MOVE_INCREMENT = 20

class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
        self.canvas.pack()
        self.snake = [(100, 100), (80, 100), (60, 100)]
        self.direction = "Right"
        self.draw_snake()
        self.move_snake()
        self.root.bind("<Key>", self.change_direction)

    def draw_snake(self):
        self.canvas.delete("snake")
        for segment in self.snake:
            x, y = segment
            self.canvas.create_oval(x, y, x+SEG_SIZE, y+SEG_SIZE, fill="green", tag="snake")

    def move_snake(self):
        head_x, head_y = self.snake[0]
        if self.direction == "Right":
            head_x += MOVE_INCREMENT
        elif self.direction == "Left":
            head_x -= MOVE_INCREMENT
        elif self.direction == "Up":
            head_y -= MOVE_INCREMENT
        elif self.direction == "Down":
            head_y += MOVE_INCREMENT
        self.snake = [(head_x, head_y)] + self.snake[:-1]
        self.draw_snake()
        self.root.after(150, self.move_snake)

    def change_direction(self, event):
        key = event.keysym
        if key in ["Up", "Down", "Left", "Right"]:
            self.direction = key

root = tk.Tk()
game = SnakeGame(root)
root.mainloop()
