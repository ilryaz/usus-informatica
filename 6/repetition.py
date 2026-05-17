from turtle import *

screensize(1000, 1000)
tracer(0)
k = 20

left(90)

pendown()

right(315)
for _ in range(7):
    forward(16 * k)
    right(45)
    forward(8 * k)
    right(135)

penup()

for x in range(-20, 20):
    for y in range(-20, 20):
        goto(x * k, y * k)
        dot(5)


done()