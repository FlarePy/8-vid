import turtle
import colorsys

screen = turtle.Screen()
screen.bgcolor('black')
screen.setup(800, 800)
screen.tracer(0)
t = turtle.Turtle()
t.speed(0)
t.hideturtle()

def section(size, hue):
    t.color(colorsys.hsv_to_rgb(hue, 0.8, 1.0))
    t.begin_fill()
    for _ in range(6):
        t.forward(size)
        t.left(60)
    t.end_fill()

def frame(frm):
    t.clear()
    for i in range(12):
        t.penup()
        t.goto(0, 0)
        t.setheading(i * 30 + frm * 2)
        t.pendown()
        for layer in range(5):
            size = 100 - layer * 15
            hue = (frm * 0.01 + i * 0.08 + layer * 0.05) % 1.0
            section(size, hue)
            t.forward(size * 0.7)
    screen.update()

def animate(frm=0):
    frame(frm)
    screen.ontimer(lambda: animate((frm + 1) % 1000), 5)

animate()
screen.exitonclick()