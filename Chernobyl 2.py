import random

while True:
    try:
        player_name = input("Enter your name: ")
        if player_name.isalpha():
            break
        else:
            print("Your name must only contain letters. Please try again.")
    except Exception:
        print("Unexpected error. Please try again.")
print("Welcome, " + player_name + "!")

while True:
    try:
        difficulty = input("Enter a difficulty. Choose easy, medium, or hard: ")
        if difficulty in ["easy", "medium", "hard"]:
            print("Great choice. You chose difficulty " + difficulty + ".")
            break
        else:
            print("Enter only easy, medium, or hard: ")
    except Exception:
        print("Unecpected error. Please try again.")

def tell_points():
    global points
    if difficulty == "easy":
        points = int(250)
    elif difficulty == "medium":
        points = int(200)
    elif difficulty == "hard":
        points = int(150)
    print("You have " + str(points) + " points.")
tell_points()

def make_stats():
    global awareness
    global strength
    global intelligence
    first = random.randint(1, points)
    second = random.randint(first, points)
    awareness = first
    strength = second - first
    intelligence = points - second
    while awareness > 100 or strength > 100 or intelligence > 100:
        if awareness > 100:
            a_overflow = awareness - 100
            awareness = awareness - a_overflow
            a = random.randint(1, a_overflow)
            strength = strength + a
            intelligence = intelligence + (a_overflow - a)
        if strength > 100:
            b_overflow = strength - 100
            strength = strength - b_overflow
            b = random.randint(1, b_overflow)
            awareness = awareness + b
            intelligence = intelligence + (b_overflow - b)
        if intelligence > 100:
            c_overflow = intelligence - 100
            intelligence = intelligence - c_overflow
            c = random.randint(1, c_overflow)
            awareness = awareness + c
            strength = strength + (c_overflow - c)
    print("Here are your stats: ")
    print("Awareness: " + str(awareness))
    print("Strength: " + str(strength))
    print("Intelligence: " + str(intelligence))

items = []

make_stats()

start = False
while start == False:
    player_input = input("Press enter to start your journey. ")
    if player_input == "":
        print("Enjoy!")
        start = True
    else:
        print("Try again!")

print("\n\nMidnight on April 26th, 1986.")
print("You awake from your peaceful slumber to 3 large explosions and the blaring of sirens.\nAll civilians, evacuate the area. Make your way to the military checkpoint immediately.\nYou jump out of your bed, and in a haste to escape your humble farming shed, you forget to pack anything.")
print("You make it out of your house, sprinting towards Valishkov Forest.\nAfter running for 10 minutes, you feel unstoppable: like you might actually escape this nightmare.\nThen, you go flying when you stumble over a tree root.")
print("Health: 80")
health = 80
direction_1 = input("\n\nAwaking after who knows how long, you find yourself completely lost, but the forest does not continue forever. ")
    

def nuclear_reactors():
    global health
    global awareness
    print("You have stumbled upon the destroyed nuclear reactors!")
    health = health - 40
    print("Your health is: " + str(health))
    a1 = random.randint(1, 100)
    if awareness > a1:
        print("But, thanks to your awareness, you look under a military crate and find iodine tablets!")
        health = health + 20
        print("Your health is now: " + str(health))
    else:
        print("You found nothing useful...")

def grocery_store():
    global strength
    global health
    global awareness
    print("You found the grocery store!")
    print("But, there is a collapsed tree blocking the entrance.")
    s1 = random.randint(1, 100)
    a1 = random.randint(1,100)
    start = False
    while start == False:
        choice = input("Do you want to move the tree? ")
        if choice == "yes":
            if strength > s1:
                print("Thanks to your strength, you moved the tree!")
                print("You go inside the grocery store.")
                if awareness > a1:
                    print("You found some food!\n\n Health: " + str(health))
            else:
                print("You couldn't move the tree because your strength is low.\nThere isn't much else here.")
            start = True
        elif choice == "no":
            print("You stay where you are.")
            start = True
        else:
            print("Enter either yes or no.")

def hospital():
    global strength
    global health
    global awareness
    print("You have found Pripyat Hospital")
    a1 = random.randint(1, 100)
    i1 = random.randint(1, 100)
    start = False
    while start == False:
        choice = input("Do you want to enter it? ")
        if choice == "yes":
            if awareness > a1:
                print("Thanks to your awareness, you found some medicine!")
                health = health + 10
                print("Health: " + str(health))
                print("You step outside of the hospital.")
                start = True
            else:
                print("There isn't really much here, so you go back outside of the hospital.")
                start = True
        elif choice == "no":
            print("You stay at the entrance.")
            start = True
        else:
            print("Enter either yes or no.")

def military():
    global strength
    global health
    global intelligence
    print("You have found an abandoned military outpost.")
    print("Except for one thing: there is a lone guard!")
    s1 = random.randint(1, 100)
    i1 = random.randint(1, 100)
    start = False
    while start == False:
        choice = input("Do you want to fight the guard or convince him? ")
        if choice ==  "fight":
            if strength > s1:
                print("You manage to overwhelm the guard.")
                print("You search the outpost and find some rations. Plus 10 health!")
                health = health + 10
                print("Your health is: " + str(health))
            else:
                print("You suprise the guard, but you are swiftly beaten. But you somehow manage to run away.")
                print("Minus 20 health.")
                health = health - 20
                print("Your health is: " + str(health))
            start = True
        elif choice == "convince":
            if intelligence > i1:
                print("You talk the guard into giving you some of his rations. Plus 10 health")
                health = health + 10
                print("Your health is: " + str(health))
                print("You then walk away.")
            else:
                print("The guard is not convinced and tells you to leave.")
            start = True
        else:
            print("Enter either fight or convince.")

visited = []
directions = ["north", "east", "south", "west"]

while len(visited) < len(directions):
    print("Here are the directions you can go in: ")
    for direction in directions:
        if direction not in visited:
            print(direction)
    direction = input("Choose where you want to go next: ")
    if direction not in directions:
        print("Enter a valid direction. ")
        continue
    if direction in visited:
        print("You've already visited that place! ")
        continue
    if direction == "north":
        nuclear_reactors()
        visited.append("north")
    if direction == "east":
        grocery_store()
        visited.append("east")
    if direction == "south":
        hospital()
        visited.append("south")
    if direction == "west":
        military()
        visited.append("west")

if health > 50:
    print("Congratulations, you have escaped Chernobyl! Game over!")
else:
    print("After some more exploring, you come across some bad radiation and succum to your wounds. Game over.")


        




