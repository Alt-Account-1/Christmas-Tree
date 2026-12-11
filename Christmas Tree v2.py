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
    t.circle(random.randint(25, 50))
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


#Falling snow
t.color("#ffffff")
for i in range(10):
    for j in range(8):
        t.penup()
        t.goto(500 - 100*(10-i), 400 - 100*(8-j))
        draw_snow = random.randint(0, 5)
        if draw_snow:
            size = random.randint(10, 25)
            t.forward(random.randint(0, 100-size))
            t.seth(270)
            t.forward(random.randint(0, 100-size))
            t.pendown()
            t.begin_fill()
            t.circle(size)
            t.end_fill()
            t.penup()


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
t.color("#228822")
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


#Is the point on the tree? (uses ray casting)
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


#Lights
colours = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]
t.color(colours[colour_choice := random.randint(0, 6)])
lights = []

#Create lights
def create_light(x, y, colour):
    light = canvas.create_oval(x-3, -y-3, x+3, -y+3, fill=colour, outline=colour)
    lights.append(light)

#Draw lights
def draw_light():
    x = random.randint(-250, 250)
    y = random.randint(-250, 300)
    if any(point_in_polygon(x, y, polygon) for polygon in tree_collision):
        create_light(x, y, colours[colour_choice])

while len(lights) < 200:
    draw_light()

#Update lights
def update_lights():
    global colour_choice
    colour_choice = (colour_choice+1)%7
    for light in lights:
        canvas.itemconfig(light, fill=colours[colour_choice], outline=colours[colour_choice])
    window.ontimer(update_lights, 2000)


#Baubles
def draw_bauble():
    t.seth(0)
    #Draw the bit the bauble hangs from
    t.color("#646464")
    t.begin_fill()
    for k in range(5):
        t.forward(10 if k < 4 else 5)
        t.right(90)
    t.end_fill()
    t.penup()
    #Draw the actual bauble
    t.color((random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))
    t.forward(110)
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

t.penup()
while len(bauble_positions) < 7:
    x = random.randint(-250, 250)
    y = random.randint(-250, 300)
    if any(point_in_polygon(x, y, polygon) for polygon in tree_collision) and not bauble_overlapping(x, y):
        t.goto(x, y)
        draw_bauble()
        bauble_positions.append((x, y))


#Star
t.goto(0, 350)
t.seth(0)
t.forward(65.45)
t.seth(180)
t.color("#bbbb44")
t.begin_fill()
for k in range(5):
    t.forward(100)
    t.left(144)
t.end_fill()


#Main loop
update_lights()

window.mainloop()
