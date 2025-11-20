import turtle

turtle.shape('turtle')
turtle.speed(0)

step = 0  # Начальный шаг

for _ in range(30):
    turtle.forward(step)
    turtle.left(90)
    step += 5  # Увеличиваем шаг на каждой итерации

turtle.done()