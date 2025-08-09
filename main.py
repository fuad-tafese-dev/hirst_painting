import random
import turtle

color_list = [
    (236, 226, 85), (211, 159, 109), (115, 176, 211), (202, 5, 69),
    (231, 53, 126), (195, 77, 20), (215, 133, 176), (194, 163, 14),
    (33, 106, 169), (10, 20, 65), (30, 189, 116), (232, 224, 4),
    (18, 28, 172), (234, 165, 197), (121, 187, 159), (203, 31, 130),
    (12, 186, 212), (10, 46, 25), (143, 216, 200), (43, 17, 11),
    (39, 132, 71), (107, 92, 210), (182, 15, 8), (127, 219, 233),
    (233, 71, 40), (169, 178, 229)
]

# Set up the screen to use RGB mode
turtle.colormode(255)

# Create a turtle object
timy = turtle.Turtle()
timy.speed("fastest")
timy.penup()  # Make sure pen is up so it doesn't draw lines when moving
timy.goto(-turtle.window_width() // 2 + 50, -turtle.window_height() // 2 + 50)
timy.hideturtle()

rows = 10  # Number of rows

# Loop to draw dots and move forward with a gap of 50 pixels
for _ in range(rows):
    for _ in range(10):  # Adjust the range for the number of dots per row
        timy.dot(20, random.choice(color_list))  # Draw a dot with a random color
        timy.forward(50)  # Move forward by 50 pixels
    timy.backward(500)  # Move back to the start of the row
    timy.left(90)  # Turn to face upwards
    timy.forward(50)  # Move up to the next row
    timy.right(90)  # Turn to face right again

# Hide the turtle after drawing


# Keep the window open until clicked
turtle.done()
