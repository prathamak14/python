import turtle
import random
import time

screen = turtle.Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)

t = turtle.Turtle()
t.speed(0)
t.width(2)

colors = ["red", "blue", "purple", "cyan", "white"]

# Flower / spiral animation
for i in range(200):
    t.color(random.choice(colors))
    t.forward(i * 0.5)
    t.right(59)
    screen.update()

t.hideturtle()

# MANITA animation
word = "MANITA"

text = turtle.Turtle()
text.hideturtle()
text.penup()
text.color("white")

# प्रत्येक अक्षरको position
positions = [-125, -75, -25, 25, 75, 125]

for letter, x in zip(word, positions):
    text.goto(x, -25)
    text.write(
        letter,
        align="center",
        font=("Arial", 40, "bold")
    )
    time.sleep(0.3)

turtle.done()