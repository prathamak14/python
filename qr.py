import turtle
import time

# Screen setup
wn = turtle.Screen()
wn.title("Love Animation")
wn.bgcolor("black")

# Turtle setup
t = turtle.Turtle()
t.speed(0)
t.color("red")
t.hideturtle()

def draw_heart(size):
    t.begin_fill()
    t.left(140)
    t.forward(size)
    t.circle(size * 0.5, 200)
    t.right(120)
    t.circle(size * 0.5, 200)
    t.forward(size)
    t.end_fill()
    t.setheading(0)  # Reset heading

# Animation loop
size = 50
while True:
    t.clear()
    draw_heart(size)
    size += 2
    if size > 150:
        size = 50
    time.sleep(0.1)