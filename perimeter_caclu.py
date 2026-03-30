# Check that users have entered a valid
# option based on a list
def string_checker(question, valid_ans=("yes", "no")):

   error = f"Please enter s valid option from the following list: {valid_ans}"

   while True:

       # Get user response and make sure it's lowercase
       user_response = input(question).lower()

       for item in valid_ans:
           # check if the user response is a word in the list
           if item == user_response:
               return item

           # check if the user response is the same as
           # the first letter of an item in the list
           elif user_response == item[0]:
               return item

       # print error if user does not enter something that is valid
       print(error)
       print()


# Ask user for width and loop until they
# enter a number that is more than zero
def num_check(question):

    error = "please enter a number that is more than zero\n"
    while True:

        try:
            # ask the user for a number
            response = float(input(question))

            #check that the number is more than zero
            if response > 0:
               return  response
            else:
                print(error)
        except ValueError:
            print(error)


def yes_no(question):
    """Checks user response to a question is yes / no (y/n), returns 'yes' or 'no' """

    while True:

        response = input(question).lower()

        # check the user says yes / no / y / n
        if response == "yes" or response == "y":
            return "yes"
        elif response == "no" or response == "n":
            return "no"
        else:
            print("please enter yes / no")


def instructions():
    """Prints instructions"""

    print("""
        *** Instructions ****
welcome to use Area/Perimeter calculation

This is a calculator that can help you quickly calculate area or length.
Precautions:
o You can only choose to calculate triangles, squares, or rectangles.
o It is impossible to calculate overly complex shapes like circles.

    """)


# Main routine Starts here

# Initialise game variables
mode = "regular"

rounds_played = 0
round_tied = 0
rounds_lost = 0

shape_list = ["triangle", "square", "rectangle", "xxx"]
game_history = []

print("   □△▭!! Welcome to shape calculation !!□△▭  ")
print()


# ask user if they wang to see the instructions and display
# them if requested
want_instructions =string_checker("Do you want to see instructions? ")

# checks users enter yes (y) or nno (no)
if want_instructions == "yes":
    instructions()

Keep_going = ""

while True:
    user_choice = string_checker("which shape you want to calculation?", shape_list)
    print("You choose", user_choice)
    formula = f"you want to calculation perimeter or area? "

    if user_choice in ["square"]:
        side = float(input("side: "))
        perimeter = 4 * side
        area = side * side


    elif user_choice in ["triangle"]:
        height = float(input("height: "))
        base = float(input("base: "))


    if user_choice == "xxx":
        break




