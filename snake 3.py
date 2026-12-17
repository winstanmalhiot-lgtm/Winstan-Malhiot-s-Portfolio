iimport turtle
import random

# declares initial length
length =  9

#makes the main screen
screen = turtle.Screen()
screen.title("Snake")
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.tracer(0)

#makes the title screen
title_screen = turtle.Turtle()
title_screen.color("white")
title_screen.goto(0, 50)
title_screen.write("SNAKE", align = "center", font = ("Arial", 45, "bold"))
title_screen.goto(0, -20)
title_screen.write("If you run into the walls, you loose", align = "center", font  = ("Arial", 15, "normal"))
title_screen.goto(0, -50)
title_screen.write("If you run into yourself, you loose", align = "center", font  = ("Arial", 15, "normal"))
title_screen.goto(0, -80)
title_screen.write("Press X to start", align = "center", font  = ("Arial", 15, "normal"))

#makes the turtle for food, the actual shape
food = turtle.Turtle()
food.shape("circle")
food.color("red")
food.hideturtle()
food.penup()

#the function to make food
def make_food():
    random_x = random.randint(-275, 275)
    random_y = random.randint(-275, 275)
    food.penup()
    food.goto(random_x, random_y)
    food.showturtle()

#the function for the game over screen
def game_over_screen():
    global game_over
    score_screen.hideturtle()
    game_over = turtle.Turtle()
    game_over.hideturtle()
    game_over.color("white")
    game_over.write("GAME OVER", align = "center", font = ("Arial", 30, "bold"))
    game_over.goto(0, -45)
    game_over.write("Your final score is: " + str(food_count), align = "center", font = ("Arial", 25, "bold"))
    game_over.goto(0, -95)
    game_over.write("Press R to restart", align = "center", font = ("Arial", 25, "bold"))

    

#the function to start the game using x
def start_game():
    global game_started
    global game_running
    if game_started:
        return
    title_screen.clear()
    game_running = True
    game_started = True
    snake.showturtle()
    for segment in segments:
        segment.showturtle()
    make_food()
    screen.ontimer(move, "10")

def restart_game():
    global length
    global game_running
    global food_count
    global segments
    global direction
    game_over.clear()
    game_running = True
    snake.penup()
    snake.goto(0, 0)
    for segment in segments:
        segment.hideturtle()
    segments = segments[:9]
    length = 9
    for i in range(length):
        segments[i].goto(0, 0 - 10 * (i + 1))
        segments[i].showturtle()
    food_count = 0
    score_screen.clear()
    score_screen.write(0, align = "center", font = ("Arial", 15, "bold"))
    screen.ontimer(move, 10)
    direction = "up"


#sets the initial food count to 0
food_count = 0

#the score screen
score_screen = turtle.Turtle()
score_screen.hideturtle()
score_screen.goto(0, 260)
score_screen.color("white")
score_screen.write(food_count, align = "center", font = ("Arial", 15, "bold"))




snake = turtle.Turtle()
snake.hideturtle()
snake.shape("square")
snake.color("green")
snake.shapesize(2, 2)
snake.goto(0,0)

# move up
def move_up():
    global direction
    direction = "up"
screen.onkeypress(move_up, "Up")

# move down
def move_down():
    global direction
    direction = "down"
screen.onkeypress(move_down, "Down")

# move left
def move_left():
    global direction
    direction = "left"
screen.onkeypress(move_left, "Left")

# move right
def move_right():
    global direction
    direction = "right"
screen.onkeypress(move_right, "Right")

# decide the direction and move
def move():
    global length
    global game_running
    global food_count
    if not game_running:
        return
    x, y =  snake.pos()
    old_position = x, y
    old_positions = []
    for segment in segments:
        old_positions.append(segment.pos())
    for i in range(length - 1, -1, -1):
        if i == 0:
            segments[i].goto(old_position)
        else:
            segments[i].goto(old_positions[i-1])
    if direction == "up":
        x, y = snake.pos()
        snake.goto(x, y + 10)
    elif direction == "down":
        x, y = snake.pos()
        snake.goto(x, y - 10)
    elif direction == "left":
        x, y = snake.pos()
        snake.goto(x - 10, y)
    elif direction == "right":
        x, y = snake.pos()
        snake.goto(x + 10, y)
    if snake.distance(food) < 20:
        food.hideturtle()
        make_food()
        for i in range(3):
            segment = turtle.Turtle()
            segment.hideturtle()
            segment.color("blue")
            segment.shape("square")
            segment.shapesize(2, 2)
            last_position = old_positions[length - 1 - i]
            segment.penup()
            segment.goto(last_position)
            segments.append(segment)
            length += 1
            segment.showturtle()
        food_count += 1
        score_screen.clear()
        score_screen.write(food_count, align = "center", font = ("Arial", 15, "bold"))
    if snake.xcor() > 280:
        game_over_screen()
        game_running = False
    elif snake.xcor() < -280:
        game_over_screen()
        game_running = False
    elif snake.ycor() > 280:
        game_over_screen()
        game_running = False
    elif snake.ycor() < -280:
        game_over_screen()
        game_running = False
    for segment in segments:
        if snake.distance(segment) < 5:
            game_over_screen()
            game_running = False
    screen.update()
    screen.ontimer(move, 50)

    

segments = []

for i in range(length):
    segment = turtle.Turtle()
    segment.hideturtle()
    segment.shape("square")
    segment.color("blue")
    segment.shapesize(2, 2)
    segment.penup()
    segment.goto(0, 0 - 10 * (i + 1))
    segments.append(segment)

game_running = False
game_started = False

direction = "up"
snake.penup()
screen.ontimer(move, 10)
screen.onkeypress(start_game, "x")
screen.onkeypress(restart_game, "r")

screen.listen()
screen.mainloop()
