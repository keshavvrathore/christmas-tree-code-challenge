import turtle

# ---------------- Helper Functions ----------------

def position(x, y):
    """Move turtle to a position without drawing"""
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()

def star(size, color):
    """Draw a filled star (used at the top of the tree)"""
    turtle.color(color)
    turtle.begin_fill()
    for _ in range(5):
        turtle.forward(size)
        turtle.right(144)
    turtle.end_fill()

def light(size, color):
    """Draw a circular decorative light"""
    turtle.color(color)
    turtle.begin_fill()
    turtle.circle(size)
    turtle.end_fill()


# ---------------- Screen Setup ----------------

screen = turtle.Screen()
screen.setup(1000, 1000)
screen.bgpic('trees.png')

turtle.speed(0)
turtle.hideturtle()


# ---------------- Decorations ----------------

# Star placed at the top of the Christmas tree
position(0, 200)
star(40, 'yellow')

# Positions for decorative lights on the tree
light_positions = [
    (-60, 100), (0, 80), (60, 100),
    (-40, 40), (40, 40)
]

# Festive colors for blinking lights
colors = ['red', 'blue', 'yellow', 'green']

current_color_index = 0
lights_on = True   # Used for keyboard interaction


# ---------------- Animation Logic ----------------

def blink_lights():
    """Blink lights by changing their colors at regular intervals"""
    global current_color_index

    if lights_on:
        turtle.clear()

        # Redraw star
        position(0, 200)
        star(40, 'yellow')

        # Draw lights with changing colors
        for x, y in light_positions:
            position(x, y)
            light(10, colors[current_color_index])

        current_color_index = (current_color_index + 1) % len(colors)

    # Repeat animation every 800 milliseconds
    screen.ontimer(blink_lights, 800)


# ---------------- Keyboard Interaction ----------------

def toggle_lights():
    """Turn blinking lights ON or OFF using keyboard"""
    global lights_on
    lights_on = not lights_on


screen.listen()
screen.onkey(toggle_lights, 'l')   # Press 'L' to toggle lights


# ---------------- Start Animation ----------------

blink_lights()
turtle.done()
