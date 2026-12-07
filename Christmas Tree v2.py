#Modules reqired
import turtle
import random

#Initialisation
t = turtle.Turtle()
t.speed(0)
t.color("#ffffff")
window = turtle.Screen()
window.bgcolor("#0088ff")
window.setup(width=1000, height=800)

#Initial movement
t.penup()
t.goto((-500, -300))
t.pendown()

#Snow
for k in range(32):
    t.begin_fill()
    t.circle(random.randint(0, 25) + 25)
    t.end_fill()
    t.penup()
    t.forward(50)
    t.pendown()
t.penup()
t.goto(-500, -400)
t.pendown()
t.begin_fill()
for k in range(2):
    t.forward(1000)
    t.left(90)
    t.forward(120)
    t.left(90)
t.end_fill()

#Tree outline
def pokey_tree_thingy(side: str, num: int, returns: bool):
    t.penup()
    t.goto(0, 350)
    t.pendown()
    t.begin_fill()
    for k in range(num):
        t.forward(150 + 15*k)
        t.left(157.5 if side == "left" else 202.5)
        t.forward(120)
        t.right(157.5 if side == "left" else 202.5)
    if not returns:
        t.seth(180)
        t.forward(378)
    t.goto(0, 350)
    t.end_fill()

t.seth(0)
t.color("#44ff44")
t.seth(225)
pokey_tree_thingy("left", 7, True)
t.seth(315)
pokey_tree_thingy("right", 7, True)
t.seth(315)
pokey_tree_thingy("right", 7, False)


#Tree stump
t.color("#996622")
t.penup()
t.goto(-100, -290)
t.pendown()
t.begin_fill()
t.seth(0)
t.forward(200)
t.seth(260)
t.forward(575.9)
t.seth(100)
t.forward(575.9)
t.end_fill()

#Baubles
canvas = window.getcanvas()
def get_colour_under_turtle():
    x, y = t.position()
    cx = window.cv.winfo_width() / 2 + x
    cy = window.cv.winfo_height() / 2 + y
    items = canvas.find_overlapping(cx, cy, cx, cy)
    if items:
        return canvas.itemcget(items[-1]m, "fill")
    return None

def draw_bauble():
    t.color((random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))
    t.seth(270)
    t.forward(100)
    t.seth(0)
    t.circle(50)

bauble_count = 0
while bauble_count < 5:
    t.goto(random.randint(-500, 500), random.randint(-400, 400))
    if get_colour_under_turtle() == "#44ff44":
        bauble_count += 1


