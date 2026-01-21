def option3_1():
    print("1: Change wager amount.")


def option3_2():
    print("2: Exit wager screen")


def option3():
    print("Make a wager")
    print("How much would you like to wager?")
    wager = input("Enter amount in increments of $5: ")
    answer = "yes"
    answerNo = "no"
    print("You will wager $" + wager + ".")
    user_input = input("Is this correct?: ")
    while user_input != answer:
        if user_input == answerNo:
            print("Please select one of the below options: ")
            input("Select one of the below options: " + option3_1() + option3_2())
        else:
            print("Please enter yes or no.")
            input("Would you like to wager $" + wager + ": ")
    print("Excellent, you will wager $" + wager)
    print("Please select your bet(s)")


print(option3())
