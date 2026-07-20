import turtle

# ==========================
# Screen
# ==========================
wn = turtle.Screen()
wn.title("Python Turtle Platformer")
wn.bgcolor("skyblue")
wn.setup(800, 600)
wn.tracer(0)

# ==========================
# Player
# ==========================
PLAYER_SIZE = 20

player = turtle.Turtle()
player.shape("square")
player.color("red")
player.penup()
player.goto(-350, -200)

player.dx = 0
player.dy = 0
player.on_ground = False

# ==========================
# Platforms
# (left x, y, width)
# ==========================
platform_data = [
    (-350, -250, 700),  # Ground
    (-200, -120, 150),
    (50, -20, 150),
    (250, 80, 150),
    (450, 180, 120),
]

platforms = []

for x, y, width in platform_data:
    p = turtle.Turtle()
    p.shape("square")
    p.color("forestgreen")
    p.penup()
    p.shapesize(stretch_wid=1, stretch_len=width / 20)

    # Center of rectangle
    p.goto(x + width / 2, y)

    p.width = width
    p.height = 20

    platforms.append(p)

# ==========================
# Goal
# ==========================
goal = turtle.Turtle()
goal.shape("triangle")
goal.color("gold")
goal.penup()
goal.goto(500, 220)

# ==========================
# Controls
# ==========================
MOVE_SPEED = 5
JUMP_POWER = 12
GRAVITY = 0.5


def left():
    player.dx = -MOVE_SPEED


def right():
    player.dx = MOVE_SPEED


def stop():
    player.dx = 0


def jump():
    if player.on_ground:
        player.dy = JUMP_POWER
        player.on_ground = False


wn.listen()
wn.onkeypress(left, "Left")
wn.onkeypress(right, "Right")
wn.onkeyrelease(stop, "Left")
wn.onkeyrelease(stop, "Right")
wn.onkeypress(jump, "space")

# ==========================
# Main Loop
# ==========================
while True:
    wn.update()

    # Gravity
    player.dy -= GRAVITY

    # ---------------------------------
    # Horizontal Collision
    # ---------------------------------
    new_x = player.xcor() + player.dx

    for p in platforms:

        left_edge = p.xcor() - p.width / 2
        right_edge = p.xcor() + p.width / 2
        top = p.ycor() + p.height / 2
        bottom = p.ycor() - p.height / 2

        player_top = player.ycor() + PLAYER_SIZE / 2
        player_bottom = player.ycor() - PLAYER_SIZE / 2

        # Vertical overlap?
        if player_bottom < top and player_top > bottom:

            # Moving right
            if (
                player.dx > 0
                and player.xcor() + PLAYER_SIZE / 2 <= left_edge
                and new_x + PLAYER_SIZE / 2 >= left_edge
            ):
                new_x = left_edge - PLAYER_SIZE / 2

            # Moving left
            elif (
                player.dx < 0
                and player.xcor() - PLAYER_SIZE / 2 >= right_edge
                and new_x - PLAYER_SIZE / 2 <= right_edge
            ):
                new_x = right_edge + PLAYER_SIZE / 2

    player.setx(new_x)

    # ---------------------------------
    # Vertical Collision
    # ---------------------------------
    new_y = player.ycor() + player.dy
    player.on_ground = False

    for p in platforms:

        left_edge = p.xcor() - p.width / 2
        right_edge = p.xcor() + p.width / 2
        top = p.ycor() + p.height / 2
        bottom = p.ycor() - p.height / 2

        player_left = player.xcor() - PLAYER_SIZE / 2
        player_right = player.xcor() + PLAYER_SIZE / 2

        if player_right > left_edge and player_left < right_edge:

            # Landing on top
            if (
                player.dy <= 0
                and player.ycor() - PLAYER_SIZE / 2 >= top
                and new_y - PLAYER_SIZE / 2 <= top
            ):
                new_y = top + PLAYER_SIZE / 2
                player.dy = 0
                player.on_ground = True

            # Hitting underside
            elif (
                player.dy > 0
                and player.ycor() + PLAYER_SIZE / 2 <= bottom
                and new_y + PLAYER_SIZE / 2 >= bottom
            ):
                new_y = bottom - PLAYER_SIZE / 2
                player.dy = 0

    player.sety(new_y)

    # ---------------------------------
    # Respawn if player falls
    # ---------------------------------
    if player.ycor() < -320:
        player.goto(-350, -200)
        player.dx = 0
        player.dy = 0

    # ---------------------------------
    # Win
    # ---------------------------------
    if player.distance(goal) < 20:
        text = turtle.Turtle()
        text.hideturtle()
        text.penup()
        text.goto(0, 0)
        text.write(
            "YOU WIN!",
            align="center",
            font=("Arial", 30, "bold")
        )
        break

wn.mainloop()