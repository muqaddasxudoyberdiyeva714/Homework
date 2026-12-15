import turtle
turtle.pensize(5)
turtle.pencolor("green")

t = turtle.Turtle()
for i in range(200):
    t.forward(i * 0.5)
    t.right(10)

turtle.done()