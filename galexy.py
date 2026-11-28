import turtle
import random

t = turtle.Turtle()
screen = turtle.Screen()

screen.bgcolor("black")
t.speed(0)
t.width(2)

colors = ["red", "blue", "purple", "cyan", "white"]

for i in range(200):
    t.color(random.choice(colors))
    t.forward(i * 0.5)
    t.right(59)

t.hideturtle()
turtle.done()