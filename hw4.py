import turtle

def draw_square(side_length=150):
    window = turtle.Screen()
    window.title('Square with Turtle')
    pen = turtle.Turtle()
    pen.speed('normal')

    for _ in range(4):
        pen.forward(side_length)
        pen.left(90)

    turtle.done()


if __name__ == '__main__':
    draw_square()
