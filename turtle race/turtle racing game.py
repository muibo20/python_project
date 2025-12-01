
from turtle import Turtle, Screen
import random

# Set up the screen
screen = Screen()
screen.setup(width=500, height=400)

# Get user bet
user_bet = screen.textinput(title="Win the Race", prompt="Which turtle will win the race? (red/orange/blue/purple/yellow/black):")

# Define turtle colors and positions
colours = ["red", "orange", "blue", "purple", "yellow", "black"]
y_locations = [20, 0, -20, -40, -60, -80]

# Create turtles
turtles = []
for turtle_index in range(6):
    timmy = Turtle(shape="turtle")
    timmy.color(colours[turtle_index])
    timmy.penup()
    timmy.goto(x=-230, y=y_locations[turtle_index])
    turtles.append(timmy)

# Start the race
race_on = True
while race_on:
    for timmy in turtles:
        if timmy.xcor() > 230:  # Check if the turtle has crossed the finish line
            race_on = False
            winning_color = timmy.pencolor()
            if winning_color == user_bet:
                screen.textinput(title="Winner!", prompt=f"The {winning_color} turtle won! You guessed correctly!")
            else:
                screen.textinput(title="Winner!", prompt=f"The {winning_color} turtle won! Better luck next time.")
            break
        # Move the turtle forward by a random distance
        timmy.forward(random.randint(0, 10))

# Exit on click
screen.exitonclick()
