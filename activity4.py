import turtle

# Create a Turtle object
t = turtle.Turtle()

# Set the speed of the turtle (optional, 1-10 or "fastest")
t.speed(5) 

# Define the side length of the square
side_length = 100

# Draw the square using a loop
for _ in range(4):
    t.forward(side_length)  # Move the turtle forward by the side length
    t.left(90)              # Turn the turtle left by 90 degrees

# Keep the window open until it's closed manually
turtle.done()