import turtle

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(0)
t.width(2)

colors = ["red", "orange", "yellow", "green", "cyan", "blue", "purple", "pink"]

for i in range(200):
    t.color(colors[i % len(colors)])
    t.forward(i * 2)
    t.left(91)

turtle.done()