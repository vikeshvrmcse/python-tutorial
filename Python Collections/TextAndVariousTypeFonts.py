import tkinter as tk
import tkinter.font as font

# Setup main window and canvas
win = tk.Tk()
win.title("Animated Text Styles")
canvas = tk.Canvas(win, width=800, height=400, bg="white")
canvas.pack()

# Define some font styles
fonts = [
    font.Font(family="Arial", size=24, weight="bold"),
    font.Font(family="Courier New", size=20, slant="italic"),
    font.Font(family="Comic Sans MS", size=26, weight="bold", slant="italic"),
    font.Font(family="Times New Roman", size=22),
    font.Font(family="Helvetica", size=28, weight="bold"),
]

# Function: Typewriter animation
def typewriter_text(text, x, y, fnt, delay=100):
    label = canvas.create_text(x, y, text="", font=fnt, anchor="nw", fill="black")
    def animate(i=0):
        if i <= len(text):
            canvas.itemconfigure(label, text=text[:i])
            canvas.after(delay, animate, i + 1)
    animate()

# Function: Color Changing Animation
def color_changing_text(text, x, y, fnt):
    label = canvas.create_text(x, y, text=text, font=fnt, anchor="nw")
    colors = ["red", "blue", "green", "orange", "purple"]
    def animate_color(i=0):
        canvas.itemconfig(label, fill=colors[i % len(colors)])
        canvas.after(400, animate_color, i + 1)
    animate_color()

# Function: Blinking Text Animation
def blinking_text(text, x, y, fnt):
    label = canvas.create_text(x, y, text=text, font=fnt, anchor="nw", fill="black")
    def blink(visible=True):
        canvas.itemconfig(label, fill="black" if visible else "")
        canvas.after(500, blink, not visible)
    blink()

# Call functions with different styles and animations
typewriter_text("Typing Text (Arial Bold)", 50, 30, fonts[0])
color_changing_text("Changing Colors (Courier Italic)", 50, 100, fonts[1])
blinking_text("Blinking Text (Comic Sans)", 50, 170, fonts[2])
typewriter_text("Second Typewriter (Times)", 50, 240, fonts[3])
color_changing_text("Helvetica Bold Rainbow", 50, 310, fonts[4])

win.mainloop()
