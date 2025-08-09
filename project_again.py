from turtle import Turtle, Screen
import random
screen = Screen()
screen.title("Turtle Race")
screen.setup(width=500, height=400)
is_race_on = False
finsh_line = Turtle()
finsh_line.penup()
finsh_line.hideturtle()
finsh_line.goto(x=230, y=180)
finsh_line.pendown()
finsh_line.goto(x=230, y=-180)
finsh_line.write("Finishing Line", align="center")
user_bet = screen.textinput("Make your bet", "Which turtle win the race? Enter a color: ")
colors = ["red", "blue", "yellow", "red", "orange", "green"]
turtles = []
starting_y = -135
for color in colors:
    new_turtle = Turtle("turtle")
    new_turtle.penup()
    new_turtle.color(color)
    new_turtle.goto(x=-230, y=starting_y)
    turtles.append(new_turtle)
    starting_y += 55

winner_turtle_color = ''
if user_bet:
    is_race_on = True

while is_race_on:
    for turtle in turtles:
        turtle.forward(random.randint(1, 10))
        if turtle.xcor() > 210:
            winner_turtle_color = turtle.pencolor()
            is_race_on = False
            break

if user_bet == winner_turtle_color:
    print("you win creat")
else:
    print("you lose")
print(f"The winner is {winner_turtle_color} color")
screen.exitonclick()