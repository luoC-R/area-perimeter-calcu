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

def calculate_type_checker(question,valid_ans=("perimeter", "area")):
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


while True:
    user_choice = string_checker("which shape you want to calculation?", shape_list)
    print("You choose", user_choice)
    formula = calculate_type_checker("you want to calculation perimeter or area. ")
    print("You choose", formula)



    if user_choice in ["square"]:
        #ask user the side of square
        side = num_check("side: ")
        # check shape type user want to calculation
        if formula == "perimeter":
            #calculation square perimeter
            perimeter = 4 * side
            print(f"The perimeter of a square is {perimeter}")
        elif formula == "area":
            area = side * side
            print(f"The area of a square is {area}")





    elif user_choice == "triangle":

        if formula == "perimeter":
            side1 = num_check("side 1: ")
            side2 = num_check("side 2: ")
            side3 = num_check("side 3: ")
            perimeter = side1 + side2 + side3
            print(f"The perimeter of triangle is {perimeter}")
        elif formula == "area":
            base = num_check("base: ")
            height = num_check("height")
            area = base * height * 0.5
            print(f"The perimeter of triangle is {area}")


    elif user_choice == "rectangle":
        width = num_check("width: ")
        long = num_check("long: ")

        if formula == "perimeter":
            perimeter = (2 * width) + (2 * long)
            print(f"The perimeter of rectangle is {perimeter}")
        elif formula == "area":
            area = width * long
            print(f"The area of rectangle is {area}")

    print()

    keep_going = yes_no("Do you want to continue calculating?")


    if keep_going == "no":
        break
    else:
        continue


print(" Thank you use the perimeter and area calculation!!! ")





