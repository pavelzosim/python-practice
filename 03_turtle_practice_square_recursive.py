import turtle

t = turtle.Turtle()
t.speed(0)
side_length = 20
increment = 20

t.width(2)

# Рисуем первый квадрат с центровкой
t.penup()
t.goto(side_length * -0.5, side_length * -0.5)
t.pendown()

for i in range(10):
    
    # Рисуем один квадрат
    for _ in range(4):
        t.forward(side_length)
        t.left(90)

    # Увеличиваем размер для следующего
    t.penup()
    side_length += increment
    # Смещаем относительно центра
    t.goto(side_length * -0.5, side_length * -0.5)
    t.pendown()
turtle.done()    