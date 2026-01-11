#Meaghan Howley 101387874
import updated_base_module_for_101387874 as myLib
import random
import sys

def open_splash_screen() -> None:
    #Opening display window
    myLib.open_surface("Arctic Journey")
        
    #Changing display window color
    myLib.fill_surface(29, 43, 83)
    

def draw_details() -> None:
    #Making background box for text
    myLib.draw_rect([120,160,400,140], [255,255,255], 80)

    #Making border on the background box
    myLib.draw_rect([127,167,388,128], [161,199,222], 6)
    
    #Top right corner detail
    #Making large box detail
    myLib.draw_rect([128,168,20,20], [161,199,222], 5)
    #Making smaller right box detail
    myLib.draw_rect([143,168,16,16], [161,199,222], 5)
    #Making smaller bottom box detail
    myLib.draw_rect([128,183,16,16], [161,199,222], 5)

    #Bottom left corner detail
    #Making large box detail
    myLib.draw_rect([128,274,20,20], [161,199,222], 5)
    #Making smaller right box detail
    myLib.draw_rect([143,278,16,16], [161,199,222], 5)
    #Making smaller top box detail
    myLib.draw_rect([128,263,16,16], [161,199,222], 5)
    
    #Top right corner
    #Making large box detail
    myLib.draw_rect([495,168,20,20], [161,199,222], 5)
    #Making smaller left box detail
    myLib.draw_rect([484,168,16,16], [161,199,222], 5)
    #Making smaller bottom box detail
    myLib.draw_rect([499,183,16,16], [161,199,222], 5)
    
    #Bottom right corner
    #Making large box detail
    myLib.draw_rect([495,274,20,20], [161,199,222], 5)
    #Making smaller left box detail
    myLib.draw_rect([484,278,16,16], [161,199,222], 5)
    #Making smaller top box detail
    myLib.draw_rect([499,263,16,16], [161,199,222], 5)
    
    #Printing title text
    myLib.draw_text(210, "Arctic Journey", [161,199,222])
    
def introduce_game(gameTitle: str) -> str:
    #Introducing game
    print(gameTitle)
    #Asking if player wants to learn more about the narrative
    ans = input("Would you like to learn more about your journey (yes/no)? ").lower()
    #making input lowercase to handle case sensitivity
    ans.lower()
    
    #Giving player more information about the game if 4 was choice
    if (ans == "yes"):
        print("You and your team members are about to embark on an incredible\n"
        "journey, spanning over 800km of the arctic's icy tundra.")
        print("Your journey will end in Gjoa Haven but along the way, you will need to navigate\n."
        "frozen rivers and lakes, snowy plains, and eskers.\n"
        "\nYou may encounter wild animals during your travels, so be on the lookout for polar\n"
        "bears, wolverine, muskox, and arctic wolves. You will be traveling by foot, with dog\n"
        "sleds carrying your supplies. Make sure to keep the dogs and supplies safe from these"
        "predators.\n"
        "\nIf you run low on food, you can try your hand at ice fishing for trout and arctic\n"
        "char or hunting animals like caribou, arctic hares, and ptarmigan.\n"
        "\nTemperatures overnight can drop to -45°C, so make sure to collect any wood you come\n"
        "across on your journey, as running out can be deadly. You will also want to keep your\n"
        "clothing in good condition; any rips can cause the jacket to lose insulation.\n"
        "\nGoodluck on your journey! I hope the arctic is kind to you.")

def fix_names(name: str) -> str:
    #stripping name of non-alphabetical characters
    name = name.strip(" !@#$%^&*?/().,:;")
    #creating new string for proper capitalization
    capitalName = ""
    for j in range(len(name)):
        #will capitalize the first letter or the letter after a space or hyphen
        if (j == 0 or name[j-1] == " " or name[j-1] == "-"):
            #checking that the character is alphabetical
            if ('a' <= name[j] <= 'z'):
                #changing lowercase letter to uppercase then adding to new string
                capitalName += chr(ord(name[j]) - 32)
            else:
                #adding unchanged character to string
                capitalName += name[j]
        else:
            #adding unchanged character to string
            capitalName += name[j]
    #return properly capitalized name
    return capitalName

def get_team_names() -> list:
    #creating loop to enter party names
    while True:
        #Creating list
        partyNames = []
        
        #Prompting party leader for name
        name = input("Please provide the name of the party leader: ")
        
        #Prompting for other team member names
        print("\nPlease provide the names of your teammates")
        
        #printing party leader name without fixing characters/captializtion
        print(f"1.{name}")
        
        #calling function to remove non-alphabetical characters and fix capitalization
        name = fix_names(name)
        #adding name to list
        partyNames.append(name)
        
        #creating for loop to append names to list
        for i in range(4):
            #getting name input
            name = input(f"{i+2}.").lower()
            #calling function to remove non-alphabetical characters and fix capitalization
            name = fix_names(name)
            #adding name to list
            partyNames.append(name)
        
        #Asking player if names entered are correct
        namesRight = input("\nAre the names correct (yes/no)? ").lower()
        #checking input
        if (namesRight == "yes"):
            print("(I am printing the names here so that it is easier to check my capitaliztion changes because"
            "my font doesn't show lowercase letters)\n"
            f"{partyNames}")
            break
        
        
        
    return partyNames

def get_character_class() -> tuple[int, int]:
    #creating while loop to ensure player input is valid
    #creating boolean variable to handle loop
    invalidCharClass = True
    while invalidCharClass:
        #Providing character classes
        print("You may pick one of the following character classes\n"
        "1.Tailor from Ottawa\n"
        "2.Farmer from Regina\n"
        "3.Carpenter from Winnipeg\n")
        #Getting player's selection
        character = int(input("What is your choice? "))
        
        #Checking what class was chosen
        if (character == 1):
            #Stating that they chose tailor
            print("\nYou have chosen tailor\n")
            #setting initial currency
            money = 1750
            #changing invalidCharClass to false to end loop
            invalidCharClass = False
        elif (character == 2):
            #Stating that they chose farmer
            print("\nYou have chosen farmer\n")
            #setting initial currency
            money = 1250
            #changing invalidCharClass to false to end loop
            invalidCharClass = False
        elif (character == 3):
            #Stating that they chose carpenter
            print("\nYou have chosen carpenter\n")
            #setting initial currency
            money = 1500
            #changing invalidCharClass to false to end loop
            invalidCharClass = False
        else:
            #printing that the input is invalid
            print("Invalid input. Please enter a number between 1 and 3.")
    
    return money, character

def get_start_location() -> tuple[int,str]:
    #creating loop to ensure a town is selected
    while True:
        #Introducing possible starting towns
        print("You may pick one of the towns to depart from\n"
        "1.Chesterfield Inlet\n"
        "2.Rankin Inlet\n"
        "3.Whale Cove\n"
        "4.Learn more about each town\n")
        #Getting player's selection
        town = int(input("What is your choice? "))
        
        #Checking what selection was entered
        if (town == 1):
            #stating they chose Chesterfield Inlet
            print("\nYou have chosen to depart from Chesterfield Inlet.\n")
            #setting starting location name
            townName = "Chesterfield Inlet"
            #breaking loop
            break
        elif (town == 2):
            #stating they chose Rankin Inlet
            print("\nYou have chosen to depart from Rankin Inlet.\n")
            #setting starting location name
            townName = "Rankin Inlet"
            #breaking loop
            break
        elif (town == 3):
            #stating they chose Rankin Inlet
            print("\nYou have chosen to depart from Whale Cove\n")
            #setting starting location name
            townName = "Whale Cove"
            #breaking loop
            break
        elif (town == 4):
            #Giving information about each town
            print("\nChesterfield Inlet is a small town that is known for its durable clothing.\n"
            "Rankin Inlet is a larger town known for their carpentry.\n"
            "Whale Cove is a small town that is known for its hunters\n")
            #since no town was actually chosen, loop repeats
        else:
            #printing that the input entered is invalid
            print("Invalid input. Please enter a number between 1 and 4.")
    
    return town, townName

def get_departure_date() -> tuple[int, int | None]:
    #creating while loop to ensure player input is valid
    #creating variable to handle while loop
    invalidMonth = True
    while invalidMonth:
        #Introducing months that player can depart in
        print(f"What month would you like to depart?\n"
        "1.January\n"
        "2.February\n"
        "3.March\n"
        "4.April\n"
        "5.May\n"
        "6.Ask for advice\n")
        #Getting player's selection
        departMonth = int(input("What is your choice? "))
        
        #seeing what month they are departing in
        if (departMonth == 1):
            #printing that they will be leaving in January.
            print("\nYou have decided to depart in January.\n")
            #Setting timeOfMonth to None (because they do not depart at a certain time)
            timeOfMonth = None
            #changing invalidMonth to false to end loop
            invalidMonth = False
            #FOR FUTURE IMPLEMENTATION: in january temperatures are extremely cold and depending on your location, it may be dark all
            #day for a period of time. Blizzards are also more likely in january. You will have the most amount of travel time before
            #ice starts melting. Polar bears and muskox are less active
        elif (departMonth == 2):
            #asking if player wants to leave in early February or late February
            print("\nThere are two times during February when you can depart\n"
            "1.Early February\n"
            "2.Late February\n")
            timeOfMonth = int(input("What is your choice? "))
            if (timeOfMonth == 1):
                #printing that they will be leaving in early February.
                print("\nYou have decided to depart in early February.\n")
                #changing invalidMonth to false to end loop
                invalidMonth = False
                #FOR FUTURE IMPLEMENTATION: early february means temperatures are still very cold, and players are more likely to get
                #hypothermia and blizzards are more likely to occur. Days are also shorter. You will have more travel time before ice
                #starts melting. Polar bears and muskox are less active
            elif (timeOfMonth == 2):
                #printing that they will be leaving in late February.
                print("\nYou have decided to depart in late February.\n")
                #changing invalidMonth to false to end loop
                invalidMonth = False
                #FOR FUTURE IMPLEMENTATION: late february will mean better temperatures and less chance of hypothermia, as well as
                #fewer blizzards. days are also longer in late february, but you have slightly less travel time. Polar bears and
                #muskox are less active
            else:
                #printing that user input is invalid
                print("Invalid input. Please enter either 1 or 2.")
        elif (departMonth == 3):
            #printing that they will be leaving in March.
            print("\nYou have decided to depart in March.\n")
            #Setting timeOfMonth to None (because they do not depart at a certain time)
            timeOfMonth = None
            #changing invalidMonth to false to end loop
            invalidMonth = False
            #FOR FUTURE IMPLEMENTATION: Leaving in march means better weather, longer days, and less chance of getting hypothermia,
            #but you have less travel time before ice starts to melt. Polar bears and muskox become more active
        elif (departMonth == 4):
            #printing that they will be leaving in April.
            print("\nYou have decided to depart in April.\n")
            #Setting timeOfMonth to None (because they do not depart at a certain time)
            timeOfMonth = None
            #changing invalidMonth to false to end loop
            invalidMonth = False
            #FOR FUTURE IMPLEMENTATION: Leaving in april means much more tolerable weather with longer days and less chance of getting
            #hypothermia, but polar bears and muskox are more active
        elif(departMonth == 5):
            #asking if player wants to leave in early May or late May
            print("\nThere are two times during May when you can depart\n"
            "1.Early May\n"
            "2.Late May\n")
            timeOfMonth = int(input("What is your choice? "))
            #checking what month they picked
            if (timeOfMonth == 1):
                #printing that they will be leaving in early May.
                print("\nYou have decided to depart in early May.\n")
                #changing invalidMonth to false to end loop
                invalidMonth = False
                #FOR FUTURE IMPLEMENTATION: early may will mean ice is somewhat melted and traveling will be difficult, but still possible
            elif(timeOfMonth == 2):
                #printing that they will be leaving in late May.
                print("\nYou have decided to depart in late May.\n")
                #changing invalidMonth to false to end loop
                invalidMonth = False
                #FOR FUTURE IMPLEMENTATION: late may will mean ice is very melted and traveling will be extremely difficult
            else:
                #printing that user input is invalid
                print("Invalid input. Please enter either 1 or 2.")
        elif (departMonth == 6):
            #Giving advice for when to leave
            print("\nYou don't want too leave too early, as the nights will be cold and the days will be short.\n"
            "You also don't want to leave too late, otherwise the ice will be soft and unsafe to travel on.")
        else:
            #printing that user input is invalid
            print("Invalid input. Please enter a number between 1 and 6")
    return departMonth, timeOfMonth

def store(itemName: str, unitCost: float, description: str) -> tuple[int,float]:
    print(description)
    totalPurchased = int(input(f"How many {itemName} would you like to purchase? "))
    totalCost = totalPurchased*unitCost
    return totalPurchased, totalCost

def draw_graphical_elements(sprite: myLib.pygame.surface.Surface) -> None:
    #Top right corner detail
        #Making large box detail
        myLib.draw_rect([0,0,40,40], [161,199,222], 5)
        #Making smaller right box detail
        myLib.draw_rect([35,0,30,30], [161,199,222], 5)
        #Making smaller bottom box detail
        myLib.draw_rect([0,35,30,30], [161,199,222], 5)
        
        #Bottom left corner detail
        #Making large box detail
        myLib.draw_rect([0,440,40,40], [161,199,222], 5)
        #Making smaller right box detail
        myLib.draw_rect([35,450,30,30], [161,199,222], 5)
        #Making smaller top box detail
        myLib.draw_rect([0,415,30,30], [161,199,222], 5)
        
        #Top right corner
        #Making large box detail
        myLib.draw_rect([600,0,40,40], [161,199,222], 5)
        #Making smaller left box detail
        myLib.draw_rect([575,0,30,30], [161,199,222], 5)
        #Making smaller bottom box detail
        myLib.draw_rect([610,35,30,30], [161,199,222], 5)
        
        #Bottom right corner
        #Making large box detail
        myLib.draw_rect([600,440,40,40], [161,199,222], 5)
        #Making smaller left box detail
        myLib.draw_rect([575,450,30,30], [161,199,222], 5)
        #Making smaller top box detail
        myLib.draw_rect([610,415,30,30], [161,199,222], 5)
        
        #blitting image
        myLib.blit_image(220, sprite, 280)
        
        #updating display
        myLib.display_update()
        
def rand_conditions(debugMode: bool) -> tuple[int, str]:
    #randomly deciding if randEvent will occur
    if debugMode:
        #chances of a random event happening are increased when debug is true
        if (random.randint(1,100) <= 50):
            #debug mode will only use events with random people in them
            nameEventIndex = [1, 3, 5]
            randEvent = random.choice(nameEventIndex)
        else:
            #random event will not occur
            randEvent = -1
    else:
        #randEvent has a 20% chance of happening
        if (random.randint(1,100) <= 20):
            #will give a number to use to select from list later on
            randEvent = random.randint(0,5)
        else:
            #random event will not occur
            randEvent = -1
    
    #generating random weather
    randWeather = random.randint(0,2)
    #getting random weather name
    if (randWeather == 0):
        randWeatherName = "Clear"
    elif (randWeather == 1):
        randWeatherName = "Snowy"
    else:
        randWeatherName = "Windy"
    
    #returning random event index and random weather name
    return randEvent, randWeatherName

def add_random_name(first: str, last: str, names: list[str]) -> str:
    #randomly selecting character's name (excludes party leader's name)
    randNameIndex = random.randint(1,4)
    #getting string value of name selected
    randName = names[randNameIndex]
    #adding selected name after the 'first' string and before the 'last' string
    newString = first + randName + last
    #returning string
    return newString

def rand_event_occurance(randEvent: int, partyNames: list[str], possibleEvents: list[str]) -> str:
    #getting the string value at randEvent index
    randEventString = possibleEvents[randEvent]
    #finding index of RANDOM_NAME
    location = randEventString.find("RANDOM_NAME")
    #checking if RANDOM_NAME is in the string
    if (location != -1):
        #getting the string before RANDOM_NAME
        start = randEventString[:location]
        #getting the string after RANDOM_NAME
        end = randEventString[location + 11:]
        #calling function to put strings together
        randEventString = add_random_name(start, end, partyNames)
    #returning the string
    return randEventString

def draw_text(randEventString: int, nextTown: str, distanceRemaining: int, randWeather: str, paceNum: int, paceName: str) -> None:
    #setting small font text to Lemon Milk
    myLib.set_font_for_small_text("LEMONMILK-Regular.otf")
    
    #outputting random event (will appear blank if no event occurs
    myLib.render_smaller_text([29,43,83], [255,255,255], randEventString, 15,0,100,320)
    #outputting distance to next town
    myLib.render_smaller_text([29,43,83], [255,255,255], f"Distance to {nextTown}: {distanceRemaining}", 15,0,130,320,)
    #outputting weather
    myLib.render_smaller_text([29,43,83], [255,255,255], f"Weather: {randWeather}", 15,0,160,320,)
    #outputting pace
    myLib.render_smaller_text([29,43,83], [255,255,255], f"Pace: {paceName}, {paceNum}km/day", 15,0,190,320)
    
    #updating display
    myLib.display_update()
    
def load_questions(filepath: str) -> dict[str, dict[str, str]]:
    """
    Loads quiz questions from a semicolon-separated txt file.
    
    Returns a dictionary:
    {
        "question text": {
            "A": "...",
            "B": "...",
            "C": "...",
            "D": "...",
            "answer": "A"
        }
    }
    """
    questions: dict[str, dict[str, str]] = {}

    with open(filepath) as file:
        for line in file:
            parts: list[str] = line.strip().split(";")
            if len(parts) != 6:
                continue  # skip malformed lines

            question, a, b, c, d, correct = parts
            questions[question] = {
                "A": a,
                "B": b,
                "C": c,
                "D": d,
                "answer": correct
            }

    return questions
    
def select_random_questions(questions: dict[str, dict[str, str]], amount: int = 3) -> list[tuple[str, dict[str, str]]]:
    """
    Chooses a specified number of random unique questions.
    Returns a list of tuples: (question_text, answer_dict).
    """
    return random.sample(list(questions.items()), amount)
    
def ask_questions(selected: list[tuple[str, dict[str, str]]]) -> int:
    """
    Asks the player each question, checks their answers,
    and displays the correct answer after each question.
    Returns how many were correct.
    """
    correct_count: int = 0

    for question_text, data in selected:
        print("\n" + question_text)
        print(f"A: {data['A']}")
        print(f"B: {data['B']}")
        print(f"C: {data['C']}")
        print(f"D: {data['D']}")

        player_answer: str = input("Your answer (A/B/C/D): ").strip().upper()
        while player_answer not in ("A", "B", "C", "D"):
            player_answer = input("Invalid choice. Enter A, B, C, or D: ").strip().upper()

        if player_answer == data["answer"]:
            print("Correct!")
            correct_count += 1
        else:
            correct_choice: str = data["answer"]
            correct_text: str = data[correct_choice]
            print(f"Incorrect. The correct answer is {correct_choice}: {correct_text}")

    return correct_count
    
def reward_food(correct_count: int) -> int:
    """
    Returns food reward based on number of correct answers.
    Adjust the rewards however you want.
    """
    if correct_count == 3:
        return 30
    elif correct_count == 2:
        return 20
    elif correct_count == 1:
        return 10
    else:
        return 0
        
def run_quiz(filepath: str) -> int:
    """
    Main function to run the quiz.
    Returns the amount of food gained.
    """
    questions = load_questions(filepath)
    selected = select_random_questions(questions)
    correct = ask_questions(selected)
    food_gained = reward_food(correct)

    print(f"\nYou answered {correct}/{len(selected)} correctly.")
    print(f"Food gained: {food_gained}\n")

    return food_gained

def main():
    #checking if there is a command line argument and if it is 'debug'
    if (len(sys.argv) > 1 and sys.argv[1] == "debug"):
        print("| DEBUG MODE |")
        #setting debugMode to true
        debugMode = True
    else:
        #setting debug mode to false
        debugMode = False
        
    
    #Calling function that will open and color the splash screen
    open_splash_screen()
    
    #Calling function that draws border and loads texts
    draw_details()
    
    #Keeping window open
    myLib.hold_surface(4000)
    
    #Calling function that handles game introduction
    introduce_game("Arctic Journey")
    
    #Calling function to assign party member names
    partyNames = get_team_names()
        
    #Calling function to get character classes
    money, characterClass = get_character_class()
    
    #Calling function to get the start location and location name
    startLocation, startLocationName = get_start_location()   
    
    #Calling function to get the departure month and what time of the month they will leave
    departMonth, timeOfMonth = get_departure_date()
    
    #Creating effects based on class and town chosen
    if (characterClass == 1 and startLocation == 1):
        #FOR FUTURE IMPLEMENTATION: Player's clothes will last longer
        print("\nPlayer's clothes will last longer")
    elif (characterClass == 2 and startLocation != 1):
        #FOR FUTURE IMPLEMENTATION: Player will have a hunting bonus
        print("\nPlayer will have a hunting bonus")
    elif (characterClass == 3 or startLocation == 2):
        #FOR FUTURE IMPLEMENTATION: Player's sled will not be damaged as quickly
        print("\nPlayer's sled will not be damaged as quickly")
    
    
    
    #Introducing store and items sold
    print("\nBefore you embark on your journey, you will need:\n   - Food for your trip\n"
    "   - Clothing to keep you warm\n   - Wood for fires\n   - Medicine for when you get sick or injured\n"
    "   - Dog teams to pull your sleds\n   - Spare parts for your sled\n   - Ammunition for your guns\n")
    
    #Setting bill to 0
    bill = 0
    #Printing amount of money owned
    print(f"You have ${money} to spend\n")
    
    #creating while loop for store setup
    while True:
        
        foodPurchased, foodCost = store("pounds of food", 0.25, "Food costs 25¢ per pound. I would recommend purchasing at least 200 pounds of food per person."
        "\nYou have a group of 5, so thats 1000 pounds of food.\n")
        
        if (foodCost > money):
            #informing player that they cannot afford the amount purchased
            print("You cannot afford this.")
        else:
            #Calculating bill
            bill+=foodCost
            #Printing bill total
            print(f"Your bill so far is ${bill}")
            #Calculating amount of money remaining
            money -= foodCost
        #Printing amount of money remaining
        print(f"You have ${money} remaining\n")
        
        woodPurchased, woodCost = store("bundles of wood", 5, "Wood costs $5 per bundle. I would recommend purchasing at least 5 bundles.\n")
        
        #Checking if player can afford amount purchased
        if (woodCost > money):
            #informing player that they cannot afford the amount purchased
            print("You cannot afford this.")
        else:
            #Calculating bill
            bill+=woodCost
            #Printing bill total
            print(f"Your bill so far is ${bill}")
            #Calculating amount of money remaining
            money -= woodCost
        #Printing amount of money remaining
        print(f"You have ${money} remaining\n")
        
        clothesPurchased, clothesCost = store("sets of clothes", 20, "A set of winter clothes costs $20. I would recommend purchasing 1 set per person and\n"
        "at least 1 extra set. You have a group of 5, so thats 6 sets.\n")
        
        #Checking if player can afford amount purchased
        if (clothesCost > money):
            #informing player that they cannot afford the amount purchased
            print("You cannot afford this.")
        else:
            #Calculating bill
            bill+=clothesCost
            #Printing bill total
            print(f"Your bill so far is ${bill}")
            #Calculating amount of money remaining
            money -= clothesCost
        #Printing amount of money remaining
        print(f"You have ${money} remaining\n")
        
        medicinePurchased, medicineCost = store("first aid kits", 15, "A first aid kit costs $15. I would recommend purchasing at least 2 kits.\n")
        
        #Checking if player can afford amount purchased
        if (medicineCost > money):
            #informing player that they cannot afford the amount purchased
            print("You cannot afford this.")
        else:
            #Calculating bill
            bill+=medicineCost
            #Printing bill total
            print(f"Your bill so far is ${bill}")
            #Calculating amount of money remaining
            money -= medicineCost
        #Printing amount of money remaining
        print(f"You have ${money} remaining\n")
            
        dogsPurchased, dogsCost = store("dog teams", 75, "A dog team costs $75, and there are 10 dogs in each team. I would recommend\n"
        "purchasing at least 3 dog teams.\n")
        
        #Checking if player can afford amount purchased
        if (dogsCost > money):
            #informing player that they cannot afford the amount purchased
            print("You cannot afford this.")
        else:
            #Calculating bill
            bill+=dogsCost
            #Printing bill total
            print(f"Your bill so far is ${bill}")
            #Calculating amount of money remaining
            money -= dogsCost
        #Printing amount of money remaining
        print(f"You have ${money} remaining\n")
        
        harnessesPurchased, harnessesCost = store("spare harnesses", 5, "A spare harness costs $5. I would recommend purchasing at least 1.\n")
        
        #Checking if player can afford amount purchased
        if (harnessesCost > money):
            #informing player that they cannot afford the amount purchased
            print("You cannot afford this.")
        else:
            #Calculating bill
            bill+=harnessesCost
            #Printing bill total
            print(f"Your bill so far is ${bill}")
            #money amount of money remaining
            money -= harnessesCost
        #Printing amount of money remaining
        print(f"You have ${money} remaining\n")
        
        runnersPurchased, runnersCost = store("spare runners", 10, "A spare runner costs $10, I would recommend purchasing at least 1.\n")
        
        #Checking if player can afford amount purchased
        if (runnersCost > money):
            #informing player that they cannot afford the amount purchased
            print("You cannot afford this.")
        else:
            #Calculating bill
            bill+=runnersCost
            #Printing bill total
            print(f"Your bill so far is ${bill}")
            #money amount of money remaining
            money -= runnersCost
        #Printing amount of money remaining
        print(f"You have ${money} remaining\n")
        
        ammunitionPurchased, ammunitionCost = store("boxes of ammunition", 5, "A box of ammunition costs $5. there are 25 bullets in a box. I would recommend\n"
        "purchasing at least 3 boxes.\n")
        
        #Checking if player can afford amount purchased
        if (ammunitionCost > money):
            #informing player that they cannot afford the amount purchased
            print("You cannot afford this.")
        else:
            #Calculating bill
            bill+=ammunitionCost
            #Printing bill total
            print(f"Your bill so far is ${bill}")
            #Calculating amount of money remaining
            money -= ammunitionCost
        #Printing amount of money remaining
        print(f"You have ${money} remaining\n")
        
        #printing what player has purchased
        print(f"You have purchased {foodPurchased} pounds of food, {woodPurchased} bundles of wood, {clothesPurchased} sets of clothing,\n"
        f"{medicinePurchased} medical kits, {dogsPurchased} dog teams, {harnessesPurchased} spare harnesses, {runnersPurchased} spare runners, and {ammunitionPurchased} boxes\n"
        "of ammunition.")
        #seeing if amounts of items purchased is correct
        storeChoice = input("Is this correct (yes/no)? ").lower()
        
        if (storeChoice == "yes"):
            #exiting loop if selections are correct
            break

    #getting sprite
    sprite = myLib.load_image("wagon_sprite_for_101387874.png")
    
    #Creating possible events
    possibleEvents = ["One of your dogs has died", "RANDOM_NAME has fallen ill", "One of your sled runners has broken",
    "RANDOM_NAME has been scratched by an arctic wolf", "A dog's harness has broken", "RANDOM_NAME's jacket was torn"]
    #Setting town names
    towns = ["Baker Lake", "Wager Bay", "Naujaat", "Fullerton", "Coral Harbour", "Nuwata", "Kinngait", "Amadjuak", "Iqaluit"]
    #Creating adjacency list
    adjListTowns = [[1,3],[2],[4,5],[4],[6,7],[7],[7],[8],[]]
    #getting town descriptions using dictionary from txt file
    townDescriptions = {}
    with open("townDescriptions.txt") as file:
        for line in file:
            key,value = line.strip().split(":",1)
            townDescriptions[key] = value
    #setting distances between towns
    distances = [[225, 210],[100],[180,250],[175],[315,200],[165],[250],[125]]
    #setting pace
    paceNum = 45
    paceName = "Steady"
    
    #printing distance to next town and what the town is called
    print("You have begun your 250km journey to Baker Lake.")
    #setting distance remaining to the distance to the next town
    distanceRemaining = 250
    #setting the next town
    nextTown = "Baker Lake"
    i = 0
    while True:
        while distanceRemaining > 0:
            #reusing same function to open the splash screen
            open_splash_screen()
            
            #calling function to raw border and blit image
            draw_graphical_elements(sprite)
            
            #calling function to create random conditions
            randEvent, randWeather = rand_conditions(debugMode)
            
            #checking if random event will occur
            if (randEvent != -1):
                #calling function to get the string for the random event
                randEventString = rand_event_occurance(randEvent, partyNames, possibleEvents)
            else:
                #setting random event string to nothing
                randEventString = ""
            
            #Calling function to display random event and the distance to the next town
            draw_text(randEventString, nextTown, distanceRemaining, randWeather, paceNum, paceName)
            
            #reduces town distance by 1
            distanceRemaining -= paceNum
            
            #pauses loop for 1000 milleseconds
            myLib.wait_pause(1000)
            
            #checking if a key was pressed
            if (myLib.was_any_key_pressed()):
                #loop breaks if key pressed
                break    
        #checking if space was pressed
        if (distanceRemaining > 0):
            while True:
                #printing weather
                print(f"\nWeather: {randWeather}")
                #printing pace
                print(f"Pace: {paceName}\n")
                
                #printing options
                print("You may:\n"
                "1.Continue on the trail\n"
                "2.Change pace\n"
                "3.Play quiz for food."
                "4.Exit (without saving)")
                userChoice = int(input("What is your choice? "))
                #checking users choice
                if (userChoice == 1):
                    break
                elif (userChoice == 2):
                    #changing pace from slow to steady
                    if (paceNum == 35):
                        paceNum = 45
                        paceName = "Steady"
                    #changing pace from steady to strenuous
                    elif (paceNum == 45):
                        paceNum = 55
                        paceName = "Strenuous"
                    #changing pace from strenuous to slow
                    else:
                        paceNum = 35
                        paceName = "Slow"
                elif (userChoice == 3):
                    food_reward = run_quiz("quizQuestions.txt")
                    foodPurchased += food_reward
                elif (userChoice == 4):
                    exit()
                else:
                    print("Please enter a number between 1-4")
        else:
            print(f"You have arrived in {nextTown}!")
            print(townDescriptions(nextTown))
            #checking if player has arrived in Iqaluit
            if (i == 8):
                exit()
            else:
                #loop will exit if input is anything besides ""
                userContinue = input(f"Press ENTER to continue or any other key to exit (without saving). ")
                if (userContinue == ""):
                    if (len(adjListTowns[i]) > 1):
                        while True:
                            #Displaying next town options
                            print(f"You may travel to (1){towns[adjListTowns[i][0]]} or (2){towns[adjListTowns[i][1]]}")
                            nextTownChoice = int(input("Enter the number beside the town you would like to travel to. "))
                            if (nextTownChoice == 1):
                                nextIndex = 0
                                break
                            elif (nextTownChoice == 2):
                                nextIndex = 1
                                break
                            else:
                                print("Please enter either 1 or 2")
                                
                        distanceRemaining = distances[i][nextIndex]
                        
                        i = adjListTowns[i][nextIndex]
                    else:
                        distanceRemaining = distances[i][0]
                        i+=1
                else:
                    exit()
                
                #printing distance to next town and what the town is called
                print(f"\nYou have begun your {distanceRemaining}km journey to {towns[i]}.")
                #setting the next town
                nextTown = towns[i]
    print("This assignment was generated with the help of Chat-GPT 5.1 accessed November 30th 2025")
        

main()