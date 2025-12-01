import turtle

def koch_line(t, length, level):
    if level == 0:
        t.forward(length)
        return
    length /= 3
    koch_line(t, length, level - 1)
    t.left(60)
    koch_line(t, length, level - 1)
    t.right(120)
    koch_line(t, length, level - 1)
    t.left(60)
    koch_line(t, length, level - 1)

def draw_snowflake(level):
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.penup()
    t.goto(-200, 120)  # стартова позиція
    t.pendown()

    for _ in range(3):
        koch_line(t, 400, level)
        t.right(120)

    turtle.done()

def main():
    try:
        level = int(input("Вкажіть рівень рекурсії (0..7 рекомендовано): ").strip())
        if level < 0:
            level = 0
    except ValueError:
        level = 3  # значення за замовчуванням
    draw_snowflake(level)

if __name__ == "__main__":
    main()
