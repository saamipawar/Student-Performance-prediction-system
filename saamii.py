# Creative Graphics using Turtle
import turtle
import random

# Setup screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Creative Spiral Flower")

# Create turtle
pen = turtle.Turtle()
pen.speed(0)
pen.width(2)

colors = ["red", "yellow", "blue", "green", "orange", "purple", "pink", "cyan"]

# Draw spiral flower
for i in range(200):
    pen.color(random.choice(colors))
    pen.forward(i * 3)
    pen.right(59)

# Hide turtle
pen.hideturtle()

# Keep window open
turtle.done()
