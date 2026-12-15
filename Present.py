import turtle

t = turtle.Turtle()
t.speed(0)

t.color("#ff4422")
t.begin_fill()
for k in range(4):
    t.forward(100)
    t.right(90)
t.end_fill()
t.color("#dd2200")
t.penup()
t.seth(180)
t.forward(10)
t.seth(0)
t.begin_fill()
for k in range(4):
    t.forward(120 if k % 2 == 0 else 30)
    t.right(90)
t.end_fill()
