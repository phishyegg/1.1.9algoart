import turtle as trtl
trtl.speed(0)
#painter will make the background
painter = trtl.Turtle()
painter.speed(0)
#create backgroud: Sky, grass, clouds, sun, house, tree base
#draw sky
painter.penup()
painter.pensize(5000)
painter.color(0.5,0.8,1)
painter.goto(0, 0)
painter.pendown()
painter.forward(1)
painter.penup()
#draw grass
painter.penup()
painter.pensize(500)
painter.pencolor(0.08, 0.6, 0.1)
painter.goto(-700, -400)
painter.pendown()
painter.forward(1400)
painter.penup()
#clouds. painter is not picked up on purpous in the for loop to make the bottom of the cloud
painter.pencolor("white")
painter.pensize(20)
paintercloudx = 300
paintercloudy = 270
for step in range(3):
    painter.goto(paintercloudx, paintercloudy)
    painter.pendown()
    painter.fillcolor("white")
    painter.begin_fill()
    painter.circle(60)
    painter.end_fill()
    paintercloudx = paintercloudx + 90
#draw sun
painter.penup()
painter.pencolor(1,1,0)
painter.goto(-450, 300)
painter.fillcolor(1,1,0)
painter.begin_fill()
painter.circle(120)
painter.end_fill()
painter.penup()
#draw house walls
painter.goto(-200, -240)
painter.setheading(45)
painter.fillcolor("tan")
painter.begin_fill()
painter.circle(200,360,4)
painter.end_fill()
painter.penup()
#draw house roof
painter.goto(-188, 25)
painter.setheading(60)
painter.fillcolor("brown")
painter.begin_fill()
painter.circle(180,360,3)
painter.end_fill()
#draw tree base
painter.penup()
painter.goto(300, -350)
painter.setheading(90)
painter.pencolor(0.65, 0.4, 0.1)
painter.pensize(80)
painter.pendown()
painter.forward(260)
painter.penup()
#end of base background

#tree leaves, tree turtle is the green of the tree
#creat shape, color, etc of the turtle and make it go where it will be on top of the tree base
tree = trtl.Turtle()
tree.speed(0)
tree.penup()
tree.shape("circle")
tree.shapesize(20)
tree.color("green")
tree.goto(300,10)
#ask how windy it is, and make the number that he user gives an int value
wind = int(input("how many mph is the wind right now?"))
#the program will do different things with each int value
while True:
    #if there is no wind, leaves will not shake
    if wind == 0:
        print("Perfet weather :D")
    #if there is slight wind, the leaves will shake a little bit
    elif wind >= 1 and wind <= 9:
        print("Windy...")
        while True:
            tree.speed(1)
            tree.forward(15)
            tree.back(30)
            tree.forward(15)
    #if it is very windy, then the leaves will shake more
    elif wind >= 10 and wind <= 25:
        print("VERY windy!!")
        while True:
            tree.speed(3)
            tree.forward(30)
            tree.back(60)
            tree.forward(30)
    #if it is extremely windy, then the leave will shake more and then the leaves will fall off the tree
    elif wind >= 26:
        tree.speed(3)
        for x in range(10):
            tree.forward(30)
            tree.back(60)
            tree.forward(30)
        tree.setheading(-90)
        tree.forward(260)
        print("The wind is so strong that the tree fell over! Woah!!")
    #while loop ends
    break

wn = trtl.Screen()
wn.mainloop()