import turtle

# Setup turtle screen
screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.title("DDA Line Drawing Algorithm")

# Create turtle object
pen = turtle.Turtle()
pen.speed(0)          # Fastest drawing
pen.penup()           # We'll manually go to each pixel
pen.hideturtle()      # Hide the turtle icon

# Draw a pixel using turtle (as a small dot)
def draw_pixel(x, y):
    pen.goto(x, y)
    pen.dot(3, "black")  # Dot size 3 and color black

# DDA Line Drawing Algorithm
def dda_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1

    steps = int(max(abs(dx), abs(dy)))
    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1

    for _ in range(steps + 1):
        draw_pixel(round(x), round(y))
        x += x_inc
        y += y_inc

# Example lines
dda_line(-200, -100, 200, 100)
dda_line(-100, 100, 100, 200)
dda_line(-150, 0, 150, 0)

# Exit on click
screen.exitonclick()
