import turtle
import argparse

def koch_curve(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch_curve(t, order - 1, size / 3)
            t.left(angle)


def draw_koch_snowflake(order, size=300):
    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-size / 2, size / (2 * 3**0.5))
    t.pendown()

    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120)

    window.mainloop()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "order", nargs='?', help="Order of the Koch snowflake (default: 3)", default=3, type=int
    )
    args = parser.parse_args()

    draw_koch_snowflake(args.order)

if __name__ == "__main__":
    main()
