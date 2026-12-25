#Modules reqired
import turtle
from PIL import Image, ImageDraw, ImageChops, ImageTk
from pathlib import Path
import sys
import random
import math
import pygame


#Initialisation
t = turtle.Turtle()
t.speed(0)
t.color("#ffffff")
window = turtle.Screen()
window.bgcolor("#0088ff")
window.setup(width=1000, height=800)
window.colormode(255)
BASE_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
SOUNDS_DIR = BASE_DIR / "Sounds"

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



#Tree outline
def pokey_tree_thingy(side: str, num: int, returns: bool) -> None:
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
tree_collision = [left_tree, right_tree, middle_tree]

tree_mask = Image.new("L", (1000, 800), 255)
mask_draw = ImageDraw.Draw(tree_mask)

for polygon in [left_tree, right_tree, middle_tree]:
    points = [
        (round(x + 500), round(400 - y))
        for x, y in polygon
    ]
    mask_draw.polygon(points, fill=0)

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
def point_in_polygon(x: int, y: int, polygon: list[tuple[int, ...]]) -> bool:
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
def create_light(x: int, y: int , colour: str) -> None:
    light = canvas.create_oval(x-3, -y-3, x+3, -y+3, fill=colour, outline=colour)
    lights.append(light)

#Draw lights
def draw_light() -> None:
    x = random.randint(-250, 250)
    y = random.randint(-250, 300)
    if any(point_in_polygon(x, y, polygon) for polygon in tree_collision):
        create_light(x, y, colours[colour_choice])

while len(lights) < 200:
    draw_light()

#Update lights
def update_lights() -> None:
    global colour_choice
    colour_choice = (colour_choice+1)%7
    for light in lights:
        canvas.itemconfig(light, fill=colours[colour_choice], outline=colours[colour_choice])
    window.ontimer(update_lights, 2000)


#Baubles
def draw_bauble() -> None:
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
def bauble_overlapping(x: int, y: int) -> bool:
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
def star(size: int, colour: str) -> None:
    star_t.color(colour)
    start_x, start_y = star_t.position()
    star_t.begin_fill()
    for k in range(5):
        star_t.forward(size)
        star_t.left(144)
    star_t.end_fill()

    centre_x = start_x - size/2
    centre_y = start_y - size/(2*math.tan(math.radians(72)))
    radius = size/(2*math.sin(math.radians(72))) * ((3-math.sqrt(5))/2)
    star_t.penup()
    for k in range(5):
        angle = math.radians(54 + 72*k)
        x = centre_x + radius*math.cos(angle)
        y = centre_y + radius*math.sin(angle)
        if k == 0:
            star_t.goto(x, y)
            star_t.pendown()
            star_t.begin_fill()
        else:
            star_t.goto(x, y)

    star_t.end_fill()
    star_t.penup()
    star_t.goto(start_x, start_y)
    star_t.seth(180)
    star_t.pendown()


yellow_colours = ["#bbbb00", "#cccc44", "#dddd88", "#eeeebb", "#ffffff"]

star_t = turtle.Turtle()
star_t.speed(0)
star_t.hideturtle()
window.tracer(0)
star_colour_index = 0

def draw_stars(start_colour_index: int) -> None:
    star_t.clear()
    star_t.penup()
    star_t.goto(0, 350)
    star_t.pendown()
    star_t.seth(0)
    star_t.forward(50)
    star_t.seth(180)
    for k in range(5):
        colour = yellow_colours[(k + start_colour_index)%5]
        star(100-20*k, colour)
        star_t.seth(198)
        star_t.forward(20/(2*math.sin(0.4*math.pi)))
        star_t.seth(180)
    window.update()

draw_stars(star_colour_index)

def update_stars() -> None:
    global star_colour_index
    star_colour_index = (star_colour_index + 1) % 5
    draw_stars(star_colour_index)
    window.ontimer(update_stars, 250)


#Falling snow
snowflakes = [
    [
        random.randint(-500, 500),
        random.randint(-400, 400),
        random.randint(3, 8),
        random.uniform(1, 3)
    ]
    for k in range(100)
]

def draw_falling_snow() -> Image.Image:
    snow_image = Image.new("RGBA", (1000, 800), (0, 0, 0, 0))
    snow_draw = ImageDraw.Draw(snow_image)
    for x, y, size, speed in snowflakes:
        px = round(x + 500)
        py = round(400 - y)
        snow_draw.ellipse(
            (px-size, py-size, px+size, py+size),
            fill=(255, 255, 255, 255)
        )
    alpha = ImageChops.multiply(
        snow_image.getchannel("A"),
        tree_mask
    )
    snow_image.putalpha(alpha)
    return snow_image

snow_photo = None
snow_item = None

def display_snow() -> None:
    global snow_photo, snow_item
    snow_image = draw_falling_snow()
    snow_photo = ImageTk.PhotoImage(snow_image)
    if snow_item is None:
        snow_item = canvas.create_image(
            -500, -400,
            anchor="nw",
            image=snow_photo
        )
        canvas.tag_lower(snow_item)
    else:
        canvas.itemconfig(snow_item, image=snow_photo)

def update_snow() -> None:
    for snowflake in snowflakes:
        snowflake[1] -= snowflake[3]
        if snowflake[1] < -400:
            snowflake[0] = random.randint(-500, 500)
            snowflake[1] = 400
    display_snow()
    window.ontimer(update_snow, 30)


#Presents
def draw_present(pos: tuple[int, int], size: int, colour: tuple[int, int, int]) -> None:
    t.penup()
    t.goto(pos)
    t.seth(0)
    t.pendown()
    #Box
    t.color(colour)
    t.begin_fill()
    for k in range(4):
        t.forward(size)
        t.right(90)
    t.end_fill()
    #Lid
    t.color((colour[0] - 34, colour[1] - 34, max(colour[2] - 34, 0)))
    t.penup()
    t.seth(180)
    t.forward(size/10)
    t.seth(0)
    t.begin_fill()
    for k in range(4):
        t.forward(size*1.2 if k % 2 == 0 else size*0.3)
        t.right(90)
    t.end_fill()
    #Ribbon
    t.color("#ffd700")
    t.seth(0)
    t.forward(size*0.6 - size/10)
    t.seth(270)
    t.begin_fill()
    for k in range(4):
        t.forward(size*1.3 if k % 2 == 0 else size/6)
        t.left(90)
    t.end_fill()

draw_present((random.randint(-300, -100), -300), 100, (255, 64, 0))
draw_present((random.randint(100, 300), -300), 100, (64, 255, 0))


#Pre-main-loop
pygame.init()
sfx = pygame.mixer.Sound(SOUNDS_DIR / "LIGHTS-CAMERA-ACTION.mp3")
sfx_channel = pygame.mixer.Channel(1)
sfx_channel.play(sfx)

#Main loop
def start_animations() -> None:
    if sfx_channel.get_busy():
        window.ontimer(start_animations, 100)
    else:
        update_lights()
        update_stars()
        update_snow()
        pygame.mixer.music.load(SOUNDS_DIR / "Jingle Bells.mp3")
        pygame.mixer.music.play(-1)

t.hideturtle()

window.ontimer(start_animations, 100)
window.mainloop()