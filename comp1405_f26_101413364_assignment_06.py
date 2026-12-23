# Student Number: 101413364
# Name: Aryan Patel

import updated_base_module_for_101413364 # the base module for the game
import random
import sys # lets me read the command line arguments so DEBUG_MODE works



# STAGE A FUNCTIONS


# Function 1
# opens the splash screen, fills in the background and puts the title on it
# no parameters, doesn't return anything
def create_window() -> None:

    updated_base_module_for_101413364.open_win("Frost Fright", 720, 450)
    updated_base_module_for_101413364.fill_win(72, 60, 50)
    updated_base_module_for_101413364.draw_rect(
        (100, 150, 520, 140), (82, 32, 10), 250
    )

    updated_base_module_for_101413364.draw_text(
        "Frost Fright", 200, (163, 204, 155)
    )


# Function 2
# draws the border around the title from assignment 1, then updates
# the screen and holds it for a few seconds
# no parameters, doesn't return anything
def create_border() -> None:

    # top two lines
    updated_base_module_for_101413364.draw_line(
        (123, 157), (597, 157), (163, 204, 155), 3
    )
    updated_base_module_for_101413364.draw_line(
        (123, 165), (597, 165), (163, 204, 155), 3
    )

    # bottom two lines
    updated_base_module_for_101413364.draw_line(
        (123, 275), (597, 275), (163, 204, 155), 3
    )
    updated_base_module_for_101413364.draw_line(
        (123, 283), (597, 283), (163, 204, 155), 3
    )

    # left two lines
    updated_base_module_for_101413364.draw_line(
        (107, 170), (107, 270), (163, 204, 155), 3
    )
    updated_base_module_for_101413364.draw_line(
        (115, 170), (115, 270), (163, 204, 155), 3
    )

    # right two lines
    updated_base_module_for_101413364.draw_line(
        (605, 170), (605, 270), (163, 204, 155), 3
    )
    updated_base_module_for_101413364.draw_line(
        (613, 170), (613, 270), (163, 204, 155), 3
    )

    # little squares in the corners
    updated_base_module_for_101413364.draw_rect(
        (105, 155, 12, 12), (163, 204, 155), 3
    )
    updated_base_module_for_101413364.draw_rect(
        (603, 155, 12, 12), (163, 204, 155), 3
    )
    updated_base_module_for_101413364.draw_rect(
        (105, 273, 12, 12), (163, 204, 155), 3
    )
    updated_base_module_for_101413364.draw_rect(
        (603, 273, 12, 12), (163, 204, 155), 3
    )

    # show the title and border, then hold the splash screen
    updated_base_module_for_101413364.display_update()
    updated_base_module_for_101413364.hold_win(4000)


# Function 3
# prints the game name and intro, then asks if they want to know more
# and prints a longer overview if they say yes
# parameter: game_title is the name of the game, doesn't return anything
def welcome_user(game_title: str) -> None:

    # intro
    print(f"Welcome to {game_title}!")
    print(
        "Welcome adventurers, seems you are here to embark "
        "on your journey into the icy heights of Zeindra."
    )

    # ask if they want to hear more about the journey
    answer = input(
        "Before we start, would you like to know more about your journey? (yes/no): "
    ).lower()

    # keep asking until they type yes or no
    while answer != "yes" and answer != "no":
        answer = input("Please enter yes or no: ").lower()

    # only show the overview if they asked for it
    if answer == "yes":

        # game overview
        print(
            "In this journey you will learn about polar ecosystems, "
            "and how to survive the harsh reality of the cold."
        )
        print(
            "You will encounter numerous hardships, travel vast distances "
            "with your party using a snow treader, all while keeping track "
            "of your food, supplies, and the condition of you and your party.\n"
        )
        print(
            "Coins will be the primary currency of your journey. You can find "
            "coins by opening treasure and completing tasks such as researching "
            "and finding Arctic species within the ecosystem."
        )
        print(
            "The cold will play a large role in your journey, so make sure "
            "that all your party members don't freeze or let the home fire go "
            "out, because your run will end with it.\n"
        )
        print(
            "Your journey will start in the mountains of Zeindra. From there, "
            "you will choose your own route through places like Frostpeak, the "
            "Tundra Flats and Sealhaven, researching the Arctic species you find "
            "along the way, until you reach Aurora, the end of your journey."
        )

    # this prints either way so there's no need for an else
    print(f"Let's get right into {game_title}!\n")


# Function 4
# lets the player pick their class and subclass
# no parameters
# returns the class number (1 is Swashbuckler, 2 is Scientist, 3 is Lumberjack),
# how many coins that class starts with, and the subclass name
def choose_class() -> tuple[int, int, str]:

    subclass = "None" # swashbucklers don't get a subclass

    # show the classes and how many coins each one starts with
    print(
        "It is time for you to pick a class!\n"
        "1) Swashbuckler (starts with 900 coins)\n"
        "2) Scientist (starts with 1200 coins)\n"
        "3) Lumberjack (starts with 700 coins)"
    )

    # ask if they want each class explained first
    answer = input(
        "Before you choose, would you like an explanation of each class? "
        "(yes/no): "
    ).lower()

    while answer != "yes" and answer != "no": # make sure it's yes or no
        answer = input("Please enter yes or no: ").lower()

    # only explain the classes if they asked
    if answer == "yes":
        print(
            "There are 3 classes to choose from. The first is the "
            "Swashbuckler, which improves your stamina, strength, and "
            "resistance to the cold. You also receive a broad sword to "
            "start with instead of your regular sword. Swashbucklers start "
            "with 900 coins.\n"
            "The Scientist class improves your research time, your ability "
            "to traverse the land, and your ability to identify species in "
            "the ecosystem. You also start with binoculars. Scientists are "
            "well funded, and start with 1200 coins.\n"
            "The Lumberjack class improves your strength and cold resistance "
            "and helps you get fuel. You also start your journey with an iron "
            "axe for cutting down trees. Lumberjacks can gather their own "
            "fuel, so they start with only 700 coins.\n\n"
            "Only the Scientist and Lumberjack have subclasses.\n\n"
            "Now that you know what each class does, select your choice below.\n"
        )

    # postcondition loop with a flag, the choice gets read inside the loop
    # and checked at the end of each pass
    valid_choice = False

    while not valid_choice:
        answer = input("Enter your choice here: ") # get their choice

        if answer in ("1", "2", "3"): # check it at the end of the pass
            valid_choice = True
        else:
            print("Please ensure that your choice is between 1-3.")

    class_number = int(answer) # turn the choice into a number

    if class_number == 1: # set the class name and starting coins for whatever they picked
        user_class = "Swashbuckler"
        starting_coins = 900
        print("That's a fine choice.")

    elif class_number == 2:
        user_class = "Scientist"
        starting_coins = 1200
        print(
            "That's a fine choice. The Scientist class has two subclasses:\n"
            "1) Biologist: Identify species at a much higher rate\n"
            "2) Ecologist: Identify different ecosystems and traverse "
            "the lands more efficiently"
        )

        answer2 = input("Enter your choice here: ")

        while answer2 not in ("1", "2"): # make sure they typed 1 or 2
            print("Please ensure that your choice is between 1-2.")
            answer2 = input("Re-enter your choice here: ")

        if answer2 == "1":
            print("You have chosen to be a Biologist.")
            subclass = "Biologist"
        else:
            print("You have chosen to be an Ecologist.")
            subclass = "Ecologist"

    else:
        user_class = "Lumberjack"
        starting_coins = 700
        print(
            "That's a fine choice. The Lumberjack class has two subclasses:\n"
            "1) Arctic Lumberjack: Gain special resistance to the cold.\n"
            "2) Wise Lumberjack: Gain more intelligence."
        )

        answer2 = input("Enter your choice here: ")

        while answer2 not in ("1", "2"):
            print("Please ensure that your choice is between 1-2.")
            answer2 = input("Re-enter your choice here: ")

        if answer2 == "1":
            print("You have chosen to be an Arctic Lumberjack.")
            subclass = "Arctic"
        else:
            print("You have chosen to be a Wise Lumberjack.")
            subclass = "Wise"

    # tell them what they picked
    print(
        f"Great pick! You have chosen the {user_class} class, "
        f"and you start with {starting_coins} coins.\n"
    )

    return class_number, starting_coins, subclass


# Function 5
# lets the player pick which month they leave in
# no parameters, returns the month as a string
def choose_starting_date() -> str:

    # show the month options
    print(
        "Choose when you would like to embark:\n"
        "1) January\n"
        "2) March\n"
        "3) May\n"
        "4) June\n"
        "5) July\n"
        "6) What is the best time to leave?"
    )

    # postcondition loop with a flag, the choice gets read inside the loop
    # and checked at the end of each pass
    valid_month = False

    while not valid_month:
        choice2 = input("Enter your choice here: ") # get their choice

        # explain the months if they picked 6
        if choice2 == "6":
            print(
                "Although there is no technical best time to leave, here is "
                "an explanation of the timeframe. Leaving earlier in the year, "
                "such as January, makes the game more difficult because you "
                "face the cold right away, but you get more time to prepare. "
                "Leaving near July gives you less time for your journey, "
                "however, you will reach the end much faster.\n"
                "Choose a month:\n"
                "1) January\n2) March\n3) May\n4) June\n5) July"
            )

        # check at the end of the pass, only an actual month (1-5) ends the loop
        if choice2 in ("1", "2", "3", "4", "5"):
            valid_month = True
        elif choice2 != "6":
            print("Please ensure that your choice is between 1-6.")

    if choice2 == "1": # turn their choice into the month name
        month = "January"
    elif choice2 == "2":
        month = "March"
    elif choice2 == "3":
        month = "May"
    elif choice2 == "4":
        month = "June"
    else:
        month = "July"

    print( # let them know what month they picked
        f"Great, sounds good! We will have your snow treader ready in "
        f"{month}. See you then, adventurer!\n"
    )

    return month


# Function 6
# lets the player pick where the journey starts
# no parameters, returns the starting location as a string
def choose_starting_location() -> str:

    # show the location options
    print(
        "Choose where you would like your journey to start:\n"
        "1) The Cavern\n"
        "2) The Canal\n"
        "3) The Rise\n"
        "4) What is each location?"
    )

    # postcondition loop with break, the choice gets read inside the loop
    # and checked at the end of each pass
    while True:
        choice = input("Enter your choice here: ") # get their choice

        # explain each spot if they picked 4
        if choice == "4":
            print(
                "The Cavern: Recommended for new players. It provides a starting "
                "shelter, an introduction to the journey, and lots of help.\n"
                "The Canal: A little farther than the Cavern, but puts you into "
                "the journey straight away. You will still have time to prepare.\n"
                "The Rise: Straight into the core of the journey. It can be "
                "difficult, but also grants you a head start.\n"
                "Choose your starting location:\n"
                "1) The Cavern\n2) The Canal\n3) The Rise"
            )

        # check at the end of the pass, only an actual location (1-3) ends the loop
        if choice in ("1", "2", "3"):
            break

        if choice != "4":
            print("Please ensure that your choice is between 1-4.")

    if choice == "1": # turn their choice into the location name
        starting_location = "Cavern"
    elif choice == "2":
        starting_location = "Canal"
    else:
        starting_location = "Rise"

    print(f"Your journey will begin at the {starting_location}.\n")

    return starting_location


# makes a string of every character in the name that isn't a letter
# strip uses this so it knows which junk characters to take off the ends of the name
# parameter: name is the name we're cleaning, returns the string of junk characters
def get_junk_characters(name: str) -> str:

    junk = []

    for character in name: # go through every character in the name
        if not character.isalpha(): # only keep the ones that aren't letters
            junk.append(character)

    return "".join(junk)


# takes junk characters off the ends of a name with the built in strip method
# stuff in the middle stays, so "*NSYNC" turns into "NSYNC" but "AC/DC" stays "AC/DC"
# parameter: name is the name to clean up, returns the stripped name
def strip_junk(name: str) -> str:

    return name.strip(get_junk_characters(name))


# fixes the capitals in a name so every word starts with a capital and the rest is lowercase
# like "jOHn jACob JINgLEheiMER" turns into "John Jacob Jingleheimer"
# uses lower, a counter controlled loop, and ord and chr like the spec says (no upper)
# parameter: name is the name to fix, returns the fixed name
def fix_capitalization(name: str) -> str:

    # make the whole name lowercase first
    lowered = name.lower()

    # in the ascii table a capital letter is 32 below its lowercase letter
    case_gap = ord("a") - ord("A")

    characters = [] # holds the fixed characters, gets joined at the end

    # counter controlled loop that goes through every character
    for i in range(len(lowered)):

        character = lowered[i]

        # it's the start of a word if it's the very first character or there's a space before it
        at_start_of_word = (i == 0 or lowered[i - 1] == " ")

        # if a letter starts a word, use ord and chr to turn it into a capital
        if character.isalpha() and at_start_of_word:
            character = chr(ord(character) - case_gap)

        characters.append(character)

    # put all the characters back together into one string
    return "".join(characters)


# deals with hyphenated names by fixing the capitals on each part and taking the hyphen out
# like "jEAn-luc" turns into "JeanLuc"
# names without a hyphen just get their capitals fixed like normal
# parameter: name is the name to fix, returns the fixed name
def fix_hyphenated_name(name: str) -> str:

    # split the name up wherever there's a hyphen
    components = name.split("-")

    fixed_components = []

    # fix the capitals on each part so each one starts with a capital letter
    for component in components:
        fixed_components.append(fix_capitalization(component))

    # join the parts back together with nothing in between so the hyphen is gone
    return "".join(fixed_components)


# cleans up a name, takes off the junk first and then fixes the capitals
# (fix_hyphenated_name handles the capitals and any hyphens)
# parameter: name is what the user typed, returns the cleaned name
def clean_name(name: str) -> str:

    return fix_hyphenated_name(strip_junk(name))


# asks for a name and cleans it up
# if there's nothing left after cleaning (like they only typed symbols) it asks again
# parameter: prompt is what gets shown when asking, returns the cleaned name
def ask_for_name(prompt: str) -> str:

    name = clean_name(input(prompt))

    while name == "": # the name needs at least one letter
        print("Please enter a name that contains letters.")
        name = clean_name(input(prompt))

    return name


# Function 7
# asks for the names of all five people in the party, leader first
# no parameters, returns a list of the five names
def fill_party() -> list[str]:

    names_correct = False # loop variable

    # keep asking until they say the names are right
    while not names_correct:

        party_member = [] # list for the party

        # the snow treader leader goes first
        # each name gets cleaned up right when it's typed in
        leader = ask_for_name("What is the first name of the snow treader leader? ")
        party_member.append(leader)

        # ask for the other four people
        print("What are the first names of the four other members in your party?")
        print(f"  1. {leader}")

        for i in range(2, 6): # members 2 to 5
            party_member.append(ask_for_name(f"  {i}. "))

        # check if the names are right
        choice = input("Are these names correct (Y/N)? ").lower()

        while choice not in ("y", "n"): # make sure it's y or n
            choice = input("Please enter Y or N: ").lower()

        if choice == "y": # names are good so leave the loop
            names_correct = True
        else: # start over
            print("Okay, enter the names of your party again.\n")

    return party_member


# Function 8
# lets the player buy one kind of supply
# parameters: supply_name is the item, cost is the price for one, description
# is a quick blurb about the item
# returns how many they bought and how much it cost in total
def buy_item(supply_name: str, cost: float, description: str) -> tuple[int, float]:

    # loop variable
    still_shopping = True

    # show what the item is
    print(description)

    # loop so they can redo the purchase if they want
    while still_shopping:

        # ask how many they want
        quantity_text = input(f"How many {supply_name} would you like to buy: ")

        # make sure they typed a whole number that's 0 or more
        while not quantity_text.isdigit():
            print("Please enter a whole number of 0 or more.")
            quantity_text = input(f"How many {supply_name} would you like to buy: ")

        quantity = int(quantity_text)
        total = cost * quantity

        # check if they're happy with it
        answer = input("Are you happy with your choices? (y/n): ").lower()

        # make sure it's y or n
        while answer not in ('y', 'n'):
            answer = input("Invalid choice, please enter either 'y' or 'n': ").lower()

        # stop if yes, go again if no
        if answer == 'y':
            still_shopping = False
        else:
            print('\n\nRestarting shop...\n\n')

    print(f'You have bought {quantity} {supply_name}, for {total} coins!')

    return quantity, total



# STAGE B FUNCTIONS (main game loop)


# makes all the snowflakes, each one gets a random spot and a random speed
# no parameters, returns a list of snowflakes where each one is [x, y, speed]
def create_snowflakes() -> list[list[int]]:

    snowflakes = []

    for i in range(45): # make 45 snowflakes and add them to the list
        snow_x = random.randint(0, 720) # random x position
        snow_y = random.randint(0, 450) # random y position
        snow_speed = random.randint(2, 6) # random speed
        snowflakes.append([snow_x, snow_y, snow_speed])

    return snowflakes


# moves every snowflake so it looks like the snow is falling
# parameter: snowflakes is the list of snowflakes, doesn't return anything
# since it changes the list directly
def update_snowflakes(snowflakes: list[list[int]]) -> None:

    for snowflake in snowflakes:
        snowflake[0] -= snowflake[2] # move it left by its speed
        snowflake[1] += 1 # move it down

        if snowflake[0] < 0: # if it goes off the left side, send it back to the right
            snowflake[0] = 720
            snowflake[1] = random.randint(0, 300) # and give it a random height

        if snowflake[1] > 350: # if it's about to hit the ground
            snowflake[1] = random.randint(-30, 0) # send it back up above the screen
            snowflake[0] = random.randint(0, 720)


# draws the background, which is the sky, the mountains and the snowy ground
# no parameters, doesn't return anything
def draw_background() -> None:

    # dark blue sky
    updated_base_module_for_101413364.fill_win(12, 24, 48, False)

    # mountains
    updated_base_module_for_101413364.draw_line(
        (0, 260), (120, 135), (35, 60, 105), 5
    )
    updated_base_module_for_101413364.draw_line(
        (120, 135), (235, 260), (35, 60, 105), 5
    )
    updated_base_module_for_101413364.draw_line(
        (190, 260), (365, 105), (25, 45, 85), 7
    )
    updated_base_module_for_101413364.draw_line(
        (365, 105), (530, 260), (25, 45, 85), 7
    )

    # darker mountains in front
    updated_base_module_for_101413364.draw_line(
        (350, 285), (500, 175), (18, 35, 70), 10
    )
    updated_base_module_for_101413364.draw_line(
        (500, 175), (650, 270), (18, 35, 70), 10
    )
    updated_base_module_for_101413364.draw_line(
        (600, 275), (680, 220), (18, 35, 70), 8
    )
    updated_base_module_for_101413364.draw_line(
        (680, 220), (720, 260), (18, 35, 70), 8
    )

    # white snowy ground
    updated_base_module_for_101413364.draw_rect(
        (0, 350, 720, 100), (245, 249, 255), 0
    )

    # blue shadow on the snow
    updated_base_module_for_101413364.draw_line(
        (0, 355), (720, 355), (195, 218, 238), 3
    )


# draws one whole frame of the game, the background, snow, wagon and text
# parameters: wagon is the current animation frame, snowflakes is the list of
# snowflakes, plus heat, distance_remaining, landmark (where we're going next)
# and current_event
# doesn't return anything
def draw_scene(wagon, snowflakes: list[list[int]], heat: int,
               distance_remaining: int, landmark: str, current_event: str) -> None:

    draw_background()

    # draw each snowflake as a tiny white square
    for snowflake in snowflakes:
        updated_base_module_for_101413364.draw_rect(
            (snowflake[0], snowflake[1], 3, 3), (255, 255, 255), 0
        )

    # draw the snow treader in the bottom left so the tracks sit on the snow
    updated_base_module_for_101413364.blit_image(wagon, 20, 292)

    # show the heat (top left), how far to the next landmark (top right)
    # and the current event (top middle) with the smaller text function
    # the arguments are font size, text, text colour, background colour, y, x (centre), padding
    updated_base_module_for_101413364.render_smaller_text(
        26, "Heat: " + str(heat), (255, 180, 90), (25, 40, 70), 18, 58, 6
    )
    updated_base_module_for_101413364.render_smaller_text(
        26, f"{landmark}: {distance_remaining} km", (200, 230, 255),
        (25, 40, 70), 25, 615, 6
    )
    updated_base_module_for_101413364.render_smaller_text(
        24, current_event, (255, 255, 255), (25, 40, 70), 65, 360, 6
    )

    # update the window
    updated_base_module_for_101413364.display_update()


# my own version of find since we're not allowed to use the built in find method
# parameters: src is the string to search through and old is what we're looking for
# returns the index where old first shows up in src, or -1 if it's not in there
def find_substring(src: str, old: str) -> int:

    # try every spot where old could start and still fit in src
    for index in range(len(src) - len(old) + 1):

        # slice out a piece the same length as old and see if it matches
        if src[index:index + len(old)] == old:
            return index

    return -1 # never found it


# swaps out the first time one string shows up in another string
# parameters: src is the string to search through, old is the part to replace,
# and new is what to put in its place
# returns the new string, or src the same as before if old isn't in it
def replace_name(src: str, old: str, new: str) -> str:

    # use my find function to get where old starts in src
    index = find_substring(src, old)

    # -1 means old isn't there so there's nothing to swap
    if index == -1:
        return src

    # slice out everything before old and everything after it
    before = src[:index]
    after = src[index + len(old):]

    # stick the new string in between the two slices
    return before + new + after


# gives a random event a chance to happen, picked from the events list
# parameters: current_event is the event on screen right now, party is the list
# of names (leader first), events is the list of all the random events,
# and debug is True when the game is in debug mode
# in debug mode events happen way more often and only the RANDOM_NAME ones get picked
# either way RANDOM_NAME gets swapped for a random party member (never the leader)
# before it shows up on screen
# returns the event to show (a new one if something happened)
def check_random_event(current_event: str, party: list[str], events: list[str],
                       debug: bool) -> str:

    if debug:
        chance = 10 # 1 in 10 each pass, so almost every second

        # in debug mode only the events with RANDOM_NAME can be picked
        possible_events = []
        for event in events:
            if find_substring(event, "RANDOM_NAME") != -1:
                possible_events.append(event)
    else:
        chance = 80 # 1 in 80 each pass, so about every 6 seconds
        possible_events = events # any event can happen

    if random.randint(1, chance) == 1:
        current_event = random.choice(possible_events) # pick a random event

        # pick someone random from the party but skip the leader (they're at index 0)
        # and put their name where RANDOM_NAME was before it gets shown
        affected_member = random.choice(party[1:])
        current_event = replace_name(current_event, "RANDOM_NAME", affected_member)

        print(current_event)

    return current_event


# updates the game numbers every pass of the game loop
# parameters: heat, distance_remaining, pass_count (how many passes the loop has done)
# and pace (steady, strenuous or grueling)
# going faster covers more ground but the party loses heat faster
# returns the new heat and distance_remaining
def update_game_values(heat: int, distance_remaining: int, pass_count: int,
                       pace: str) -> tuple[int, int]:

    if pace == "steady":
        speed = 1 # km covered each pass
        heat_interval = 10 # lose 1 heat every 10 passes
    elif pace == "strenuous":
        speed = 2
        heat_interval = 8
    else: # grueling
        speed = 3
        heat_interval = 6

    if pass_count % heat_interval == 0: # the cold slowly takes heat away
        heat -= 1

    distance_remaining -= speed # the snow treader moves forward

    if distance_remaining < 0: # don't let the distance go under 0
        distance_remaining = 0

    return heat, distance_remaining


# gives back the list of month names (January is index 0)
# no parameters
def get_month_names() -> list[str]:

    return [
        "January", "February", "March", "April", "May", "June", "July",
        "August", "September", "October", "November", "December"
    ]


# moves the date ahead one day and goes to the next month when it needs to
# parameters: day and month_index (January is 0)
# returns the new day and month_index
def advance_date(day: int, month_index: int) -> tuple[int, int]:

    # how many days are in each month, same order as get_month_names()
    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    day += 1

    if day > days_in_month[month_index]: # go to the 1st of the next month
        day = 1
        month_index = (month_index + 1) % 12

    return day, month_index


# turns the heat into a word for how healthy the party is
# parameter: heat, returns "good", "fair" or "poor"
def get_health(heat: int) -> str:

    if heat >= 70:
        health = "good"
    elif heat >= 40:
        health = "fair"
    else:
        health = "poor"

    return health


# picks random weather for the next part of the trip
# no parameters, returns the weather as a string
def choose_weather() -> str:

    return random.choice(["clear", "light snow", "foggy", "windy", "freezing"])


# QUIZ MINIGAME
# the functions in this section were generated with ChatGPT (see the transcripts in the zip)


# reads all the quiz questions from the text file into a list
# each question is a dictionary with the question, the A to D options and the right answer
# parameter: filename (the questions file), returns the list of questions (empty if the file is missing)
def load_questions(filename: str) -> list[dict[str, str]]:
    # Read the multiple-choice questions from a text file.
    questions = []

    try:
        file = open(filename, "r", encoding="utf-8")

        while True:
            # Read the question and its four choices.
            question = file.readline()

            # Stop when the end of the file is reached.
            if question == "":
                break

            question = question.strip()

            # Skip blank lines between questions.
            if question == "":
                continue

            option_a = file.readline().strip()
            option_b = file.readline().strip()
            option_c = file.readline().strip()
            option_d = file.readline().strip()
            answer = file.readline().strip()

            # Store the question and its choices in a dictionary.
            question_data = {
                "question": question,
                "A": option_a,
                "B": option_b,
                "C": option_c,
                "D": option_d,
                "answer": answer
            }

            questions.append(question_data)

        file.close()

    except FileNotFoundError:
        print("Error: The question file could not be found.")

    return questions


# picks random questions for the quiz without picking the same one twice
# parameters: questions (every question from the file) and amount (how many to pick)
# returns the list of picked questions
def select_questions(questions: list[dict[str, str]], amount: int) -> list[dict[str, str]]:

    # can't pick more questions than there are
    if amount > len(questions):
        amount = len(questions)

    # random.sample never picks the same question twice
    selected_questions = random.sample(questions, amount)

    return selected_questions


# shows a question and its A to D options, then asks the player for their answer
# keeps asking until they type A, B, C or D (lowercase works too)
# parameter: question (one question from the list)
# returns the player's answer as A, B, C or D
def ask_question(question: dict[str, str]) -> str:

    print("\n" + question["question"])

    print("A. " + question["A"])
    print("B. " + question["B"])
    print("C. " + question["C"])
    print("D. " + question["D"])

    answer = input("Enter your answer (A/B/C/D): ").upper().strip()

    # keep asking until it's a real option
    while answer not in ["A", "B", "C", "D"]:
        print("Invalid answer. Please enter A, B, C or D.")
        answer = input("Enter your answer (A/B/C/D): ").upper().strip()

    return answer


# checks if the player's answer is the right one
# parameters: player_answer and correct_answer
# returns True if they match and False if they don't
def check_answer(player_answer: str, correct_answer: str) -> bool:

    if player_answer == correct_answer:
        return True
    else:
        return False


# runs the quiz, asks every question, keeps score and shows the result at the end
# parameter: questions (the questions picked for this quiz)
# returns how many the player got right
def run_quiz(questions: list[dict[str, str]]) -> int:

    score = 0

    print("\nARCTIC KNOWLEDGE QUIZ")
    print("Test your knowledge of Arctic ecosystems!")
    print("Answer the following questions to earn supplies.\n")

    for question in questions:

        player_answer = ask_question(question)

        correct_answer = question["answer"]

        if check_answer(player_answer, correct_answer):
            print("Correct! Well done, explorer!")
            score += 1

        else:
            print("Incorrect!")
            print("The correct answer was:", correct_answer)

    print("\nYou answered", score, "out of", len(questions), "questions correctly.")

    return score


# works out which supplies the player gets based on their score (out of 5)
# parameter: score
# returns a dictionary of how many of each supply they earned
def calculate_reward(score: int) -> dict[str, int]:

    reward = {
        "canned meat": 0,
        "fuel": 0,
        "hand warmer": 0,
        "tents": 0
    }

    if score == 1:
        reward["canned meat"] = 1

    elif score == 2:
        reward["canned meat"] = 1
        reward["hand warmer"] = 1

    elif score == 3:
        reward["canned meat"] = 2
        reward["hand warmer"] = 1

    elif score == 4:
        reward["canned meat"] = 2
        reward["fuel"] = 1

    elif score == 5:
        reward["canned meat"] = 3
        reward["fuel"] = 2
        reward["tents"] = 1

    return reward


# adds the quiz rewards to the party's supplies
# parameters: inventory (what the party has) and reward (what they just earned)
# returns the updated inventory
def update_inventory(inventory: dict[str, int], reward: dict[str, int]) -> dict[str, int]:

    for item in reward:
        inventory[item] += reward[item]

    return inventory


# runs the whole quiz from start to finish: loads the questions, picks 5, runs the quiz,
# works out the reward and adds it to the inventory
# parameter: inventory (the party's supplies)
# returns the updated inventory
def play_arctic_quiz(inventory: dict[str, int]) -> dict[str, int]:

    questions = load_questions("arctic_questions.txt")

    # if the file couldn't be read there's nothing to quiz on
    if len(questions) == 0:
        print("The quiz could not be started.")
        return inventory

    quiz_questions = select_questions(questions, 5)

    score = run_quiz(quiz_questions)

    reward = calculate_reward(score)

    inventory = update_inventory(inventory, reward)

    # if they didn't earn anything just say so, otherwise print a line for each supply
    if sum(reward.values()) == 0:
        print("\nYou didn't collect any supplies this time.")

    else:
        print("\nYou collected the following supplies:")

        for item in reward:
            if reward[item] > 0:

                # take the s off for just 1 (like "1 tent" instead of "1 tents")
                if reward[item] == 1:
                    print("You collected 1", item.rstrip("s") + ".")
                else:
                    print("You collected", reward[item], item + ".")

    return inventory


# shows the date, weather, health and pace along with the trail menu
# lets the player change pace or take the quiz as many times as they want until
# they continue or quit
# parameters: date_text, weather, health, pace, and inventory (the party's supplies,
# the quiz can add to it)
# returns the pace (it might have changed), True to keep going or False to quit,
# and the inventory (it might have changed too)
def show_trail_menu(date_text: str, weather: str, health: str, pace: str,
                    inventory: dict[str, int]) -> tuple[str, bool, dict[str, int]]:

    # postcondition loop with break, the menu gets shown and the choice
    # gets read inside the loop, then checked at the end of each pass
    while True:
        print("\n-------------------------")
        print(f"      {date_text}")
        print("-------------------------\n")
        print(f"Weather: {weather}")
        print(f"Health:  {health}")
        print(f"Pace:    {pace}\n")
        print(
            "You may:\n"
            "    1. Continue on trail\n"
            "    2. Change pace\n"
            "    3. Take the Arctic knowledge quiz\n"
            "    4. Exit the game (without saving)\n"
        )

        choice = input("What is your choice? ")

        # switch to the next pace if they picked 2
        if choice == "2":
            if pace == "steady":
                pace = "strenuous"
            elif pace == "strenuous":
                pace = "grueling"
            else:
                pace = "steady"

        # run the quiz if they picked 3, it gives back the inventory with any rewards added
        if choice == "3":
            inventory = play_arctic_quiz(inventory)

        # check at the end of the pass
        if choice in ("1", "4"):
            break

        if choice not in ("2", "3"):
            print("Please enter 1, 2, 3 or 4.")

    return pace, choice == "1", inventory


# loads the 5 animation frames of the snow treader into a list
# (the wheels turn and the tracks move a bit more in each one)
# no parameters, returns the list of frames
def load_wagon_frames() -> list:

    wagon_frames = []

    for frame_number in range(1, 6):
        wagon_frames.append(
            updated_base_module_for_101413364.read_image(
                f"wagon_sprite_for_101413364_{frame_number}.png"
            )
        )

    return wagon_frames


# prints the ending message depending on how the journey ended
# parameters: heat, game_over (True if the player quit early) and
# final_landmark (the last stop), doesn't return anything
def show_ending(heat: int, game_over: bool, final_landmark: str) -> None:

    if heat <= 0:
        print("Your heat has run out! You have frozen to death.")
    elif game_over:
        print("You have ended your journey early. See you next time!")
    else:
        print(f"Congratulations! Your party has made it to {final_landmark}!")


# gives back the names of all the landmarks on the map
# the index of each name is its number on the graph, so this works as the legend
# (0 is Frostpeak, 1 is Icefall, and so on)
# no parameters, returns the list of names
def get_landmark_names() -> list[str]:

    return [
        "Frostpeak",    # 0
        "Icefall",      # 1
        "Tundra Flats", # 2
        "Sealhaven",    # 3
        "Whitewood",    # 4
        "Driftfloe",    # 5
        "Glacier",      # 6
        "Aurora"        # 7
    ]


# gives back the adjacency matrix for the map, it's a list of lists of booleans
# adjacency_matrix[a][b] is True if there's a path going from landmark a to landmark b
# the paths only go one way (towards Aurora) so the party can't go in circles
# no parameters, returns the adjacency matrix
def get_adjacency_matrix() -> list[list[bool]]:

    # columns:  0      1      2      3      4      5      6      7
    return [
        [False, True,  True,  False, False, False, False, False], # 0 Frostpeak
        [False, False, False, False, True,  False, False, False], # 1 Icefall
        [False, False, False, True,  True,  False, False, False], # 2 Tundra Flats
        [False, False, False, False, False, True,  False, False], # 3 Sealhaven
        [False, False, False, False, False, True,  True,  False], # 4 Whitewood
        [False, False, False, False, False, False, False, True ], # 5 Driftfloe
        [False, False, False, False, False, False, False, True ], # 6 Glacier
        [False, False, False, False, False, False, False, False]  # 7 Aurora
    ]


# gives back how far (in km) each path on the map is, set up the same way as the adjacency matrix
# distance_matrix[a][b] is the distance from landmark a to landmark b (0 means there's no path)
# no parameters, returns the distance matrix
def get_distance_matrix() -> list[list[int]]:

    # columns: 0  1   2    3    4    5   6    7
    return [
        [0, 80, 110, 0,   0,  0,  0,   0  ], # 0 Frostpeak
        [0, 0,  0,   0,   90, 0,  0,   0  ], # 1 Icefall
        [0, 0,  0,   100, 70, 0,  0,   0  ], # 2 Tundra Flats
        [0, 0,  0,   0,   0,  50, 0,   0  ], # 3 Sealhaven
        [0, 0,  0,   0,   0,  60, 120, 0  ], # 4 Whitewood
        [0, 0,  0,   0,   0,  0,  0,   90 ], # 5 Driftfloe
        [0, 0,  0,   0,   0,  0,  0,   100], # 6 Glacier
        [0, 0,  0,   0,   0,  0,  0,   0  ]  # 7 Aurora
    ]


# finds every landmark you can go to next from the landmark you're at
# it goes across that landmark's row in the adjacency matrix and keeps the columns that are True
# parameters: adjacency_matrix and current (the number of the landmark you're at)
# returns a list of the landmark numbers you can go to (empty if it's the end of the trail)
def get_next_landmarks(adjacency_matrix: list[list[bool]], current: int) -> list[int]:

    next_landmarks = []

    for column in range(len(adjacency_matrix[current])):
        if adjacency_matrix[current][column]: # there's a path from current to this landmark
            next_landmarks.append(column)

    return next_landmarks


# asks the player which way they want to go when the trail splits
# parameters: names (the landmark names), current (the landmark number you're at)
# and options (the landmark numbers you can go to from here)
# returns the number of the landmark they picked
def choose_next_landmark(names: list[str], current: int, options: list[int]) -> int:

    # show where they can go from here
    print(f"\nFrom {names[current]}, you could proceed to:")
    for i in range(len(options)):
        print(f"    {i + 1}. {names[options[i]]}")

    # postcondition loop with break, keep asking until they pick one of the options
    while True:
        choice = input("In which direction will you continue on the trail? ")

        if choice.isdigit() and 1 <= int(choice) <= len(options):
            break

        print(f"Please enter a number from 1 to {len(options)}.")

    # turn their choice (1, 2, ...) back into the landmark's number on the graph
    return options[int(choice) - 1]


# reads the landmark descriptions from the text file into a dictionary
# in the file each landmark is its name on one line, then its description on the next line
# (blank lines between landmarks are skipped)
# the dictionary uses the landmark name as the key and the description as the value
# parameter: filename is the name of the text file
# returns the dictionary (empty if the file couldn't be read)
def load_descriptions(filename: str) -> dict[str, str]:

    descriptions = {}

    # reading a file can throw an exception (like if the file is missing), so catch it
    # instead of letting the game crash
    try:
        file_handle = open(filename, "r", encoding="utf-8")

        # postcondition loop with break, read the file one line at a time until the end
        while True:
            name = file_handle.readline()

            if name == "": # readline gives back an empty string at the end of the file
                break

            name = name.strip() # take off the newline at the end

            if name == "": # skip blank lines between landmarks
                continue

            # the line after the name is that landmark's description
            descriptions[name] = file_handle.readline().strip()

        file_handle.close()

    except FileNotFoundError:
        print(f"Couldn't find {filename}, so the landmark descriptions won't show up.")
    except:
        print(f"Something went wrong reading {filename}, so some descriptions might be missing.")

    return descriptions


# gives back the picture file for each landmark, the name is the key and the file is the value
# no parameters, returns the dictionary
def get_landmark_image_files() -> dict[str, str]:

    return {
        "Frostpeak": "landmark_frostpeak_for_101413364.png",
        "Icefall": "landmark_icefall_for_101413364.png",
        "Tundra Flats": "landmark_tundra_flats_for_101413364.png",
        "Sealhaven": "landmark_sealhaven_for_101413364.png",
        "Whitewood": "landmark_whitewood_for_101413364.png",
        "Driftfloe": "landmark_driftfloe_for_101413364.png",
        "Glacier": "landmark_glacier_for_101413364.png",
        "Aurora": "landmark_aurora_for_101413364.png"
    }


# gives back the short caption shown under each landmark's picture
# the landmark name is the key and the caption is the value
# no parameters, returns the dictionary
def get_landmark_captions() -> dict[str, str]:

    return {
        "Frostpeak": "Frostpeak - The First Mountain Stop",
        "Icefall": "Icefall - Frozen Waterfalls",
        "Tundra Flats": "Tundra Flats - The Endless Plain",
        "Sealhaven": "Sealhaven - The Rocky Shore",
        "Whitewood": "Whitewood - The Frozen Forest",
        "Driftfloe": "Driftfloe - The Shifting Shortcut",
        "Glacier": "Glacier - The Moving Giant",
        "Aurora": "Aurora - The Final Destination"
    }


# loads every landmark picture once at the start so it doesn't reload them at each stop
# the pictures are already 720 x 450, the same size as the game window
# no parameters, returns a dictionary with the landmark name as the key and its picture as the value
def load_landmark_images() -> dict:

    image_files = get_landmark_image_files()
    images = {}

    for name in image_files:
        images[name] = updated_base_module_for_101413364.read_image(image_files[name])

    return images


# shows the picture of the landmark the party just reached in the game window,
# with its caption in a box at the bottom
# if there's no picture for it, the normal background gets drawn instead
# parameters: name (the landmark name) and images (the dictionary of pictures)
# doesn't return anything
def draw_landmark_image(name: str, images: dict) -> None:

    if name in images:
        # fill with black first, then put the picture over the whole window
        updated_base_module_for_101413364.fill_win(0, 0, 0, False)
        updated_base_module_for_101413364.blit_image(images[name], 0, 0)
    else:
        draw_background()

    # put the caption at the bottom middle of the window
    captions = get_landmark_captions()
    if name in captions:
        updated_base_module_for_101413364.render_smaller_text(
            28, captions[name], (255, 255, 255), (25, 40, 70), 418, 360, 8
        )

    updated_base_module_for_101413364.display_update()


# shows the picture and the description for the landmark the party just reached, then waits for ENTER
# parameters: name (the landmark name), descriptions (the dictionary of descriptions)
# and images (the dictionary of landmark pictures)
# doesn't return anything
def show_landmark_description(name: str, descriptions: dict[str, str],
                              images: dict) -> None:

    # show the landmark's picture in the game window
    draw_landmark_image(name, images)

    # look the landmark up in the dictionary by its name
    if name in descriptions:
        print(f"\n{descriptions[name]}")
    else:
        print(f"\nYou have arrived at {name}.") # just in case it's not in the file

    input("\nPress ENTER on your keyboard to return to the trail.")


# shows the end credits (references) when the game ends
# no parameters, doesn't return anything
def show_credits() -> None:

    print("\nThank you for playing.\n")
    print("Generated with the help of ChatGPT, by OpenAI and accessed December 1 and December 3, 2026.\n")
    # the reference the assignment 3 sprite utility printed for the snow treader sprite
    print("Snow treader sprite adapted from 'Game-icons.net', specifically:")
    print("    https://game-icons.net/1x1/delapouite/surfer-van.html")
    print("    https://game-icons.net/1x1/skoll/tank-tread.html")
    # the landmark pictures were made with Gemini, so they get credited too
    print("\nLandmark images generated with Gemini, by Google and accessed December 4, 2026.")


# runs the actual journey (stage B), opens the game window and travels the map
# landmark by landmark using the adjacency matrix, until the party makes it to Aurora,
# freezes or quits
# when the trail splits the player gets to pick which way to go
# parameters: month is the month they picked, party is the list of names,
# events is the list of random events (both are needed for the random events),
# debug is True if the game started in debug mode, and descriptions is the
# dictionary of landmark descriptions, and inventory is the party's supplies
# (the quiz in the trail menu can add to it)
# doesn't return anything
def play_journey(month: str, party: list[str], events: list[str], debug: bool,
                 descriptions: dict[str, str], inventory: dict[str, int]) -> None:

    # the map: the landmark names, the adjacency matrix and how far each path is
    names = get_landmark_names()
    adjacency_matrix = get_adjacency_matrix()
    distance_matrix = get_distance_matrix()

    # main game window
    updated_base_module_for_101413364.open_win(
        "Frost Fright - Arctic Journey", 720, 450
    )

    heat = 100 # this goes down over time
    game_over = False # turns True if the player quits
    current_event = "Journey begins!"
    pace = "steady" # can be changed in the trail menu

    # the trip starts on the 1st of the month they picked
    day = 1
    month_index = get_month_names().index(month)

    wagon_frames = load_wagon_frames()
    landmark_images = load_landmark_images() # the pictures shown when you reach a landmark
    current_frame = 0 # which animation frame gets drawn next
    pass_count = 0 # counts every pass of the game loop

    # make the snowflakes, they start in random spots so it looks like it's snowing
    snowflakes = create_snowflakes()

    # every starting spot leads to Frostpeak (landmark 0), which is 120 km away
    next_landmark = 0
    distance_to_next = 120
    current = 0 # the landmark the party is at (gets set when they arrive somewhere)

    # the menu only opens when they press a key, so tell them how at the start
    print("\nPress any key in the game window at any time to open the trail menu.")

    # postcondition loop with break, travel from landmark to landmark until the trip ends
    while True:

        distance_remaining = distance_to_next
        print(f"\nThe journey to {names[next_landmark]} is {distance_remaining} km.")

        # clear out any keys pressed before this part of the trip started
        # so only keys pressed while travelling open the menu
        updated_base_module_for_101413364.did_user_press_key()

        # postcondition loop, runs at least once and checks if it
        # should stop at the end of each pass
        while True:

            update_snowflakes(snowflakes)

            current_event = check_random_event(current_event, party, events, debug) # needs the party, events and debug flag

            draw_scene(
                wagon_frames[current_frame], snowflakes, heat,
                distance_remaining, names[next_landmark], current_event
            )

            # go to the next animation frame, and back to the first one after the last
            current_frame = (current_frame + 1) % len(wagon_frames)

            pass_count += 1
            heat, distance_remaining = update_game_values(
                heat, distance_remaining, pass_count, pace
            )

            # a day goes by every 25 passes (about 2 seconds)
            if pass_count % 25 == 0:
                day, month_index = advance_date(day, month_index)

            # if they press a key in the game window, stop and open the trail menu
            # so they can change pace, take the quiz, keep going or quit
            if updated_base_module_for_101413364.did_user_press_key():
                date_text = f"{get_month_names()[month_index]} {day}"
                pace, keep_travelling, inventory = show_trail_menu(
                    date_text, choose_weather(), get_health(heat), pace, inventory
                )

                if not keep_travelling: # they chose to quit
                    game_over = True
                else:
                    # clear out any keys pressed while the menu was open
                    updated_base_module_for_101413364.did_user_press_key()

            # short delay so the animation looks smooth (around 12 frames a second)
            updated_base_module_for_101413364.time_delay(80)

            # check at the end of the pass
            if game_over or heat <= 0 or distance_remaining <= 0:
                break

        # leave early if they quit or froze
        if game_over or heat <= 0:
            break

        # they made it, so this landmark is now where the party is
        current = next_landmark

        # show this landmark's picture, then look up its description in the dictionary and show it
        show_landmark_description(names[current], descriptions, landmark_images)

        # check the adjacency matrix for where they can go from here
        options = get_next_landmarks(adjacency_matrix, current)

        if len(options) == 0: # nowhere left to go, so this is the end of the trail
            break
        elif len(options) == 1: # only one way to go, so no need to ask
            next_landmark = options[0]
        else: # the trail splits, so the player picks
            next_landmark = choose_next_landmark(names, current, options)

        # get how far it is to the next landmark from the distance matrix
        distance_to_next = distance_matrix[current][next_landmark]

    show_ending(heat, game_over, names[current])
    show_credits()


# MAIN


# runs the whole game, stage A (the setup and the shop) and then stage B (the journey)
# no parameters, doesn't return anything
def main() -> None:

    # the game goes into debug mode if you run it with DEBUG_MODE at the end, like
    # python comp1405_f26_101413364_assignment_06.py DEBUG_MODE
    debug = "DEBUG_MODE" in sys.argv[1:]

    if debug:
        print("*** DEBUG MODE ON ***\n")

    # read the landmark descriptions into a dictionary as soon as the game starts
    descriptions = load_descriptions("landmark_descriptions_for_101413364.txt")

    # all the random events that can pop up on the trail
    # it's kept in main instead of being a global, and gets passed to the functions that need it
    # the ones with RANDOM_NAME get a party member's name swapped in when they happen
    events = [
        "RANDOM_NAME has frostbite on their fingers!",
        "RANDOM_NAME slipped on the ice and hurt their ankle!",
        "RANDOM_NAME spotted a rare snowy owl!",
        "An avalanche has blocked the path ahead!",
        "A blizzard has slowed down the snow treader!",
        "You discovered a new Arctic species!",
        "The snow treader's engine froze overnight!"
    ]

    # stage A, the splash screen, intro and all the starting choices
    create_window()

    create_border()

    welcome_user("Frost Fright")

    class_number, coins, subclass = choose_class()

    location = choose_starting_location()

    month = choose_starting_date()

    party = fill_party()

    # start of the shop
    print(
        "\nBefore you embark on your journey, there are resources "
        "that you might want to grab first!"
    )

    # lists for the name, price and description of everything in the shop
    # same index in each list is the same item
    item_names = ["Canned Meat", "Fuel", "Hand Warmers", "Tents", "Small Fishing Lures"]
    item_costs = [15.0, 30.0, 12.5, 42.5, 2.5]
    item_descriptions = [
        "First item is canned meat. Your hunger may deplete, and to preserve "
        "stamina you need to keep your hunger and your party's hunger above 50. "
        "I recommend buying around 10 cans. They cost 15 coins per can.\n"
        "Canned meat replenishes 15 hunger.",

        "The second item is fuel. You need fuel to keep the fire at the home "
        "base running. If your fire runs out, so will your journey. I recommend "
        "at least 2 canisters at 30 coins each.\n"
        "Fuel replenishes 20% to the fire.",

        "Third, we have hand warmers. They temporarily increase one party "
        "member's body temperature and are a one time use. "
        "They cost 12.5 coins each.",

        "Tents shelter you during the night and allow tired party members "
        "to rest during the day. They cost 42.5 coins each.",

        "Small fishing lures allow you to fish for food and other items. "
        "They have a 50 percent chance to break after each catch and cost "
        "2.5 coins each."
    ]

    user_shopping = True # loop variable

    # big loop around the whole shop in case they want to start over
    while user_shopping:

        print("FF Shop:") # list everything they can buy
        for i in range(len(item_names)):
            print(f"{i + 1}. {item_names[i]}")

        print("This is our shop, where you can buy items.")

        # coins and the total spent go back to the start every time the shop restarts
        coins_left = coins
        running_total = 0
        quantities = [] # how many of each item they bought, same order as item_names

        # show how many coins they have
        print(
            f"Before leaving you should buy equipment and supplies. You have "
            f"{coins_left} coins in your purse, but you don't have to spend it all now.\n"
        )

        # buy each item one at a time
        for i in range(len(item_names)):

            # loop variable to check what buy_item() gives back
            invalid_input = True

            while invalid_input:

                # call buy_item() and save how many they bought and what it cost
                quantity, total_item_cost = buy_item(
                    item_names[i], item_costs[i], item_descriptions[i]
                )

                # check if they spent more than they have
                if total_item_cost > coins_left:
                    # keep them in the loop
                    print(
                        f'Wait a minute... You only have {coins_left} coins, and you tried '
                        f'to buy {quantity} {item_names[i]}, are you trying to scam us!'
                    )
                    print(f'Remember that you have {coins_left} coins, and please re-enter your choices.')
                else:
                    # take the coins off, add to the total and leave the loop
                    coins_left = coins_left - total_item_cost
                    running_total = running_total + total_item_cost
                    quantities.append(quantity)
                    print(f"Your bill so far is: {running_total:.2f} coins\n")
                    invalid_input = False

        choice = input( # ask if they're happy with everything
            "Are you happy with your choices? (y/n)\n"
            "If not, you can restart the buying process.\n"
            "Enter your choice here: "
        ).lower()

        while choice not in ("y", "n"): # make sure it's y or n
            choice = input("Please enter either y or n: ").lower()

        if choice == "y": # done shopping
            print("Exiting the shop...")
            user_shopping = False
        else: # go back to the shop, coins and the total reset at the top of the loop
            print("\nBringing you back to the shop...\n")

    # quick summary of their choices before the trip starts
    print(
        f"\nYour party ({', '.join(party)}) will leave the {location} in {month} "
        f"with {coins_left:.2f} coins. Good luck!\n"
    )

    # the party's supplies, made from what they bought in the shop
    # (the quiz can add more, the names match the ones the quiz rewards use)
    inventory = {
        "canned meat": quantities[0],
        "fuel": quantities[1],
        "hand warmer": quantities[2],
        "tents": quantities[3],
        "fishing lures": quantities[4]
    }

    # stage B, the journey
    play_journey(month, party, events, debug, descriptions, inventory) # the random events need the party, events and debug flag

main()
