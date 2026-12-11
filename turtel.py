import turtle
screen = turtle.Screen()
screen.bgcolor("dark green")
screen.title("Desi Mandala")

board = turtle.Turtle
board.speed("fastest")
board.hideturtle()

colors = ["red", "maroon", "crimson", "chery"]
for i in range(80):
    board.color(colors[i % len(colors)])
    board.width(2)
    board.forward(i * 2)
    board.right(91)

board.penup()
board.goto(0, -60)
board.setheading(90)
board.pendown()
board.color("lime", "green")
board.begin_fill()

board.penup()
board.goto(0, 0)
board.pendown()
petal_c = ["yellow", "gold"]

for i in range(36):
    board.color(petal_c[i % len(petal_c)],
    petal_c[(i + 2) % len(petal_c)])
    board.begin_fill()
    for  j in range(4):
        board.forward(55)
        board.right(90)
    board.end_fill()
    board.right(10)

turtle.done()