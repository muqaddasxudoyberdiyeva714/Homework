import turtle
turtle.pensize(5)
turtle.pencolor("green")

t = turtle.Turtle()
points = [
    (0, 0),
    (-120, 60),
    (-120, -100),
    (0, -160),
    (120, -100),
    (120, 60),
    (0, 0),
    (0, 160),
    (120, 60),
    (0, 0),
    (0, -160),
    (-120, -100)
]

t.penup()
t.goto(points[0])
t.pendown()

for point in points[1:]:
    t.goto(point)

turtle.done()