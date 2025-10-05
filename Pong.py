import turtle as t
screenh = 1600
screenw = 900
ts = t.Screen()
#Screen
screenh = 1600
screenw = 900
ts.bgcolor("black")
ts.title("Pong Game")
ts.setup(screenh, screenw)
#BAll
ball = t.Turtle()
ball.shape('circle')
ball.color('white')
ball.penup()
#Right Pad
rpadt = t.Turtle()
rpadt.shape("square")
rpadt.color('white')
rpadt.penup()
rpadt.shapesize(7,1,1)
rpadt.setpos(-750,0)
rpadt.left(90)
rpadt.shapesize(1,7,1) 
rpadt.speed(10)
def cmove_f():
    rpadt.forward(10)
#Left Pad
lpad = t.Turtle()
lpad.shape("square")
lpad.color('white')
lpad.penup()
lpad.shapesize(7,1,1)
lpad.setpos(750,0)

#Game Code:
ts.listen()
ts.onkey( cmove_f,"Up")


t.done()