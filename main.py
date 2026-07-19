import turtle
import random

screen = turtle.Screen()
screen.setup(500, 500)
screen.setworldcoordinates(-250, -250, 250, 250)
tur = turtle.Turtle()
tur.shape("square")
tur.penup()

turtle.tracer(0,0)

startX = -200
startY = -200

def drawPixel():
    tur.goto(-250, -250)

    for y in range(20):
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
            tur.pendown()
        print("new line")

drawPixel()
screen.mainloop()