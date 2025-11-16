'''
Стандартная библиотека Python содержит модуль turtle, предназначенный для обучения программированию.
Этот модуль содержит набор функций, позволяющих управлять черепахой. Черепаха умеет выполнять небольшой
набор команд, а именно:
'''

# Рисуем квадрат

'''
import turtle
turtle.shape('turtle')
turtle.forward(50)
turtle.left(90)
turtle.forward(50)
turtle.left(90)
turtle.forward(50)
turtle.left(90)
turtle.forward(50)
'''

import turtle

turtle.shape('turtle')
turtle.speed(1) # Установим скорость для наглядности (по желанию)

# Квадрат имеет 4 стороны, поэтому повторяем цикл 4 раза
for _ in range(4):
    turtle.forward(50)  # Двигаемся вперед на 50 шагов
    turtle.left(90)     # Поворачиваем налево на 90 градусов

# Завершаем работу окна
turtle.done()
