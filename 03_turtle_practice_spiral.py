import turtle

turtle.shape('turtle')
turtle.speed(0)

step = 0  # Начальный шаг

for _ in range(360):
    turtle.forward(step)
    turtle.left(15)
    step += 0.1  # Увеличиваем шаг на каждой итерации

"""
angle = 0
a = 0.5  # Коэффициент роста спирали

for _ in range(360 * 3):  # 3 полных оборота
    radius = a * angle
    x = radius * math.cos(math.radians(angle))
    y = radius * math.sin(math.radians(angle))
    turtle.goto(x, y)
    angle += 1    
"""

turtle.done()