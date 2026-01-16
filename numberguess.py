import random
OPTION_ONE = 1 #global constant for menu options
OPTION_TWO = 2 #global constant for menu options
OPTION_THREE = 3 #global constant for menu options
TOP_5 = 5 #global constant to use for the top 5 list
FILE_NAME = "Best Scores.txt"

def main():
    score_list = load_from_file(FILE_NAME) #variable to track scores
    menu_selection = display_menu() #this variable calls the menu function and grabs the user's response
    while menu_selection != OPTION_THREE:
        if menu_selection == OPTION_ONE:
            again = "y" #seting priming read for "play again" functionality
            while again == "y" or again == "Y":#loop to 
                print(f"I'm thinking of a number between 1 and 100...\n")
                current_score = play_game() #getting the current score by playing the game
                score_list = score_processing(score_list, current_score)
                print(f"\nWould you like to play again?\n")
                again = input("Enter 'y' for Yes, and 'n' for No to return to the : ")#input variable for user to determine if they want to play again
                #note that the user can press any key to exit        
        elif menu_selection == OPTION_TWO:
            try:
                display_scores(score_list)
            except:
                print(f"No scores recorded yet, try playing the game first.")
        menu_selection = display_menu() #takes the user's menu input to pick the correct function
    print(f"\nExiting the program, Goodbye!")

def play_game(): #this function contains the actual gameplay loop
    all_guesses = [] #a list for storing all guessed numbers
    target_number = random.randint(1,10) #creates a random number for user to guess
    #print all previously guessed numbers here
    thrown_exception = True #a variable to help with exception handling
    while thrown_exception == True:#this loop checks if the initial input is valid
        try:
            current_guess = int(input("Enter an integer for your guess: "))
            thrown_exception = False
        except ValueError:
            print(f"I'm sorry, this input was invalid.")
    while current_guess != target_number: #this loop keeps the player guessing 
        thrown_exception = True #resetting this variable inside the loop so we don't get stuck later
        all_guesses.append(current_guess)
        print(f"{all_guesses}")
        if current_guess > target_number:
            print(f"{current_guess} is too high, guess lower!")
        elif current_guess < target_number:
            print(f"{current_guess} is too low, guess higher!")
        while thrown_exception == True: #another validation loop for subsequent inputs
            try:
                current_guess = int(input("Guess again: "))
                thrown_exception = False #reusing the same variable
            except ValueError:
                print(f"I'm sorry, this input was invalid.")
    all_guesses.append(current_guess)
    score = len(all_guesses) #the user's score is the number of guesses they make, and we return it to the main function.
    print(f"Congratulations, {target_number} is right! You guessed it in {score} tries!")
    return score

def display_menu():
    menu = ["1. Play Game", "2. View Scores", "3. Exit"] #creating the menu to print out
    print(f"\nWelcome to Number Guesser!\n")
    response = 0 #setting an initial condition for the user's input
    for index in range(len(menu)):
        print(f"{menu[index]}")
    if response > OPTION_THREE or response < OPTION_ONE:
        try:
            response = int(input("\nPlease input a valid option number to make your selection: ")) #grabbing the user's input
        except ValueError:
            print (f"\nI'm sorry, that input wasn't recognized.\n")       
    else:
        return response
    return response

def display_scores(list_of_scores):
    for index in range(len(list_of_scores)):
        print(f"{list_of_scores[index]}")
    print(f"\nYour best score is {min(list_of_scores)}.")

def compare_scores(list_of_scores, current_score):
    if len(list_of_scores) == TOP_5:
        score_floor = max(list_of_scores)
        if score_floor < current_score:
            print(f'The current best scores is {score_floor}, good try!')
            return False
        elif score_floor == current_score:
            print("You tied for the best score! Great job!")
            return True
        elif score_floor > current_score:
            print(f"Your score has been added to the Top 5! Amazing!")
            return True
    else:
        print(f"You set a new best score!")
        return True

def score_processing(scores, current_score):
    if compare_scores(scores, current_score)== True:
        scores.append(current_score)
        scores.sort()
        scores = scores[0:5]
        save_to_file(scores)
        return scores
    else:
        return scores

def load_from_file(filename): #loads any existing best score file
    best_scores = [] #initialize a list 
    try:
        best_scores_file = open(filename, 'r') #defining the file object
        line = int(best_scores_file.readline()) #variable to process line reading
        while line != '':
            #line = line.rstrip('\n')
            best_scores.append(line)
            line = int(best_scores_file.readline()) #variable to process line reading
        best_scores_file.close()
        return best_scores
    except:
        return best_scores

def save_to_file(list_of_scores): #saves list to to_do_list file
    tempfile = open(FILE_NAME, 'w') #defining the file object
    for count in range(len(list_of_scores)):
        tempfile.write(str(list_of_scores[count])+'\n')
        count +=1
    tempfile.close()

main()
