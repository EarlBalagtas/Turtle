import turtle as t
import random

t.bgcolor("lightblue")
t.title("Catch the Ball Game")
t.setup(width=600, height=800)

player = t.Turtle()
player.shape("turtle")
player.color("brown")
player.penup()
player.speed(0)
player.goto(0, -250)

ball = t.Turtle()
ball.shape("circle")
ball.color("red")
ball.penup()
ball.speed(0)
ball.goto(random.randint(-280, 280),250)
ball.dy = -3

score = 0

def moveleft():
    x= player.xcor() - 20
    if x < -280: x = -280
    player.setx(x)

def moveright():
    x= player.xcor() + 20
    if x > 280: x = 280
    player.setx(x)

t.listen()
t.onkey(moveleft, "Left")
t.onkey(moveright, "Right")

while True:
    # Move ball
    ball.sety(ball.ycor() + ball.dy)

    # Ball hits bottom
    if ball.ycor() < -280:
        ball.goto(random.randint(-280, 280), 250)

    # Collision with player
    if player.distance(ball) < 20:
        score += 1
        print("Score:", score)
        ball.goto(random.randint(-280, 280), 250)
t.done()

