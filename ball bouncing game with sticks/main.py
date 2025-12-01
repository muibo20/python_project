from turtle import Screen, Turtle
import time

screen = Screen()

screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong")
#screen.tracer(0) 

class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.goto(position)

    def go_up(self):
        if self.ycor() < 250:  # Prevent paddle from going out of bounds
            new_y = self.ycor() + 40
            self.goto(self.xcor(), new_y)

    def go_down(self):
        if self.ycor() > -240:  # Prevent paddle from going out of bounds
            new_y = self.ycor() - 40
            self.goto(self.xcor(), new_y)

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("circle")
        self.penup()
        self.x_move = 10
        self.y_move = 10

    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def ybounce(self):
        self.y_move *= -1

    def xbounce(self):
        self.x_move *= -1

    def reset(self):
        self.goto(0, 0)
        #self.x_move *= -1 

# Initialize paddles and ball
r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))
ball = Ball()

# Key bindings to control paddles
screen.listen()
screen.onkey(r_paddle.go_up, "Up")
screen.onkey(r_paddle.go_down, "Down")
screen.onkey(l_paddle.go_up, "w")
screen.onkey(l_paddle.go_down, "s")

# Game loop
game_is_on = True
while game_is_on:
    time.sleep(0.01)
    ball.move()  
    screen.update()  # Manually update the screen to allow smoother animation

    # Bounce the ball off the top and bottom walls
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.ybounce()

    # Bounce the ball off the paddles
    if ball.xcor() > 320  and ball.distance(r_paddle) < 50:
        ball.xbounce()
    
    if ball.xcor() < -320  and ball.distance(l_paddle) < 50:
        ball.xbounce()

    # Reset the ball if it goes past the paddles
    if ball.xcor() > 380:
        ball.reset()

    if ball.xcor() < -380:
        ball.reset()
