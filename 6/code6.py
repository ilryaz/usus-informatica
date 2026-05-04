from turtle import *

screensize(1000, 1000)
shape("turtle")
k = 20
x = 17

left(90)
tracer(0)
pendown()

for _ in range(5):
    forward(x * k)
    right(90)
    forward(3 * k)

penup()

for px in range(1, 25):
    for py in range(-2, 20):
        goto(px * k, py * k)
        dot(3, "red")

done()