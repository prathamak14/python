import turtle
import time

t = turtle.Turtle()
screen = turtle.Screen()

screen.bgcolor("black")
t.color("pink")
t.left(90)
t.width(2)
t.speed(0)
turtle.tracer(0, 0)

def draw_branch(length, depth):
    if depth == 0:
        t.dot(2, "pink")
        return
    t.forward(length)
    turtle.update()
    time.sleep(0.01)
    
    t.left(25)
    draw_branch(length * 0.7, depth - 1)
    
    t.right(50)
    draw_branch(length * 0.7, depth - 1)
    
    t.left(25)
    t.backward(length)
    turtle.update()
    time.sleep(0.01)

start = time.time()
duration = 10
max_depth = 9

while True:
    t.clear()
    draw_branch(60, max_depth)
    
    if time.time() - start > duration:
        break

t.hideturtle()
turtle.done()