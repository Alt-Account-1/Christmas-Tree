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
window.colormode(255)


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
left_tree = [
    (0, 350),
    (-106.07, 243.93),
    (4.80, 289.86),
    (-111.87, 173.18),
    (-1.01, 219.11),
    (-128.29, 91.83),
    (-17.42, 137.75),
    (-155.31, -0.14),
    (-44.44, 45.78),
    (-192.93, -102.71),
    (-82.07, -56.79),
    (-241.17, -215.89),
    (-130.30, -169.96),
    (-300.01, -339.67),
    (-189.14, -293.75),
    (0, 350)
]
right_tree = [
    (0, 350),
    (106.07, 243.93),
    (-4.80, 289.86),
    (111.87, 173.18),
    (1.01, 219.11),
    (128.29, 91.83),
    (17.42, 137.75),
    (155.31, -0.14),
    (44.44, 45.78),
    (192.93, -102.71),
    (82.07, -56.79),
    (241.17, -215.89),
    (130.30, -169.96),
    (300.01, -339.67),
    (189.14, -293.75),
    (0, 350)
]
middle_tree = [
    (0, 350),
    (106.07, 243.93),
    (-4.80, 289.86),
    (111.87, 173.18),
    (1.01, 219.11),
    (128.29, 91.83),
    (17.42, 137.75),
    (155.31, -0.14),
    (44.44, 45.78),
    (192.93, -102.71),
    (82.07, -56.79),
    (241.17, -215.89),
    (130.30, -169.96),
    (300.01, -339.67),
    (189.14, -293.75),
    (-188.86, -293.75),
    (0, 350)
]
tree_collision = [left_tree + right_tree + middle_tree]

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
def point_in_polygon(x, y, polygon):
    inside = False
    n = len(polygon)
    j = n - 1
    for i in range(n):
        xi, yi = polygon[i]
        xj, yj = polygon[j]
        if ((yi > y) != (yj > y)) and \
           (x < (xj - xi) * (y - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside

def draw_bauble():
    t.penup()
    t.color((random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))
    t.seth(270)
    t.forward(100)
    t.seth(0)
    t.pendown()
    t.begin_fill()
    t.circle(50)
    t.end_fill()
    t.penup()

bauble_positions = []
def bauble_overlapping(x, y):
    for bx, by in bauble_positions:
        distance = ((x - bx)**2 + (y - by)**2)**0.5
        if distance < 100:
            return True
    return False

bauble_count = 0
t.penup()
while bauble_count < 5:
    x = random.randint(-250, 250)
    y = random.randint(-250, 300)
    if any(point_in_polygon(x, y, polygon) for polygon in tree_collision) and not bauble_overlapping(x, y):
        t.goto(x, y)
        draw_bauble()
        bauble_positions.append((x, y))
        bauble_count += 1
