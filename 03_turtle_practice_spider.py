import turtle

t = turtle.Turtle()
t.speed(1)
side_length = 50
increment = 12

t.width(2)

for i in range(12):
    
    # 
    t.forward(side_length)
    t.stamp()
    t.backward(side_length)
    t.left(360/12)

turtle.done()    