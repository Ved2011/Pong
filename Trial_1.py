import turtle as t
ts = t.Screen
ta = t.Turtle()
ta.shape("turtle")
ta.shapesize = ()
ta.speed = (0)
for i in range(4):
    ta.forward(100)
    ta.right(90)
ta.teleport(-40, -50)
for i in range(100):
    for _ in range(5):
        ta.forward(100)
        ta.right(144)
ta.teleport(-100, -100)
t.done()