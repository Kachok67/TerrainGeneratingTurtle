import turtle
import random

screen = turtle.Screen()
screen.setup(500, 500)
screen.setworldcoordinates(-400, -400, 400, 400)

tur = turtle.Turtle()
tur.penup()

blocks = [] # List to save all the block coordinates for accurate colision

turtle.tracer(0,0)

startX = -400
startY = -400


def drawPixel():
    tur.shapesize(0.55,0.55)

    tur.goto(-250, -250)

    for y in range(40):
        tur.shape("square")
        height = random.randint(17,20)
        for x in range(height):
            tur.penup()
            tur.goto(startX+y*20, startY+x*20)

            if x < random.randint(5,8):
                tur.color("gray")
            else:
                tur.color("Chocolate")
            
            if x == height-1:
                tur.color("green")
            

            tur.stamp()
            blocks.append((startX+y*20, startY+x*20))
            tur.pendown()
        print("new line")
    turtle.hideturtle()

drawPixel()
screen.mainloop()