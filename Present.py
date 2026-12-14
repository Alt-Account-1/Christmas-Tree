import turtle

t = turtle.Turtle()
t.speed(0)

t.color("#ff4422")
t.begin_fill()
for k in range(4):
    t.forward(100)
    t.left(90)
t.end_fill()
t.color("#dd2200")
t.begin_fill()
for k in range(4):
    t.forward(100 if k % 2 == 0 else 10)
    t.left(90)
t.end_fill()
