import turtle
turtle.pensize(10)
turtle.pencolor("green")
#turtle.fillcolor("yellow")

t = turtle.Turtle()

for i in range(200):
    t.forward(i * 2)
    t.right(90)

turtle.done()
