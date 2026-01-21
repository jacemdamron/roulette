# Welcome user to the game
print("Welcome to Roulette!")
print("This game has a $5 minimum.")
print("You must be 21 years of age or older to play.")

# Does user want to play?
user_input = input("Would you like to play Roulette?: ")
answer = "yes" or "Yes"
answerNo = "no"
while user_input.lower() != answer:
    if user_input.lower() == answerNo:
        print("Oh no! Thank you for playing!")
        exit()
    else:
        print("Please enter yes or no.")
        user_input = input("Would you like to play Roulette?: ")
print("Excellent!")

# Get name of player
name = input("Enter your name: ")
age = input("Enter your age: ")
if age.lower() >= str("21"):
    print("Thank you " + name + "!")
elif age.lower() <= str("20"):
    print("Sorry, you must be at least 21 years of age to play.")
    exit()

# Get Amount player will play with
print("How much money would you like to play with?")
playerWallet = input("Enter amount in increments of $5: ")
while str(playerWallet)[-1] != "5":
    if str(playerWallet)[-1] != "5":
        print("Please enter amount in increments of $5.")
        playerWallet = input("Enter amount in increments of $5: ")
print("Your playing with $" + playerWallet)

# What does the Player want to do?
# Create a list

options = ["1: Add funds to wallet", "2: See bets and payouts", "3: Make a wager", "4: Cash-out", "5: Quit"]
input("Please select an option?: ", "1: Add funds to wallet", "2: See bets and payouts", "3: Make a wager", "4: Cash-out", "5: Quit")



# Build 2D Roulette Board
# Colored Numbers/Backgrounds on Roulette Board
from Colors import Colors, Bg


def space():
    print("                ", end="")


def spaceb():
    print("                ", end="")


def green_bg_white_text(text):
    print(Bg.green, "  ", text, "|", Colors.reset, end="")


def green_bg_white_textn(text):
    print(Bg.green, "", text, text, Colors.reset)


def red_bg_white_text(text):
    print(Bg.red, text, Colors.reset, end="")


def red_bg_white_texts(text):
    print(Bg.red, text, " ", Colors.reset, end="")


def red_bg_white_textn(text):
    print(Bg.red, text, Colors.reset)


def red_bg_white_textsn(text):
    print(Bg.red, text, "", Colors.reset)


def black_bg_white_text(text):
    print(Bg.black, text, Colors.reset, end="")


def black_bg_white_textn(text):
    print(Bg.black, text, Colors.reset)


def black_bg_white_texts(text):
    print(Bg.black, text, " ", Colors.reset, end="")


def black_bg_white_textsn(text):
    print(Bg.black, text, "", Colors.reset)


def oneto18():
    print(Bg.green, "1to18 ", end="|")


def even():
    print(Bg.green, "EVEN  ", end="|")


def red():
    print(Bg.red, "RED   ", end="|")


def black():
    print(Bg.black, "BLACK ", end="|")


def odd():
    print(Bg.green, "ODD   ", end="|")


def nineteento36():
    print(Bg.green, "19to36", end="|")


def first12():
    print(Bg.green, "1st 12", end="|")


def second12():
    print(Bg.green, "2nd 12", end="|")


def third12():
    print(Bg.green, "3rd 12", end="|")


def twoto1():
    print(Bg.green, "2to1", end="")


rouletteRow0 = space(), green_bg_white_text(0), green_bg_white_textn(00)
rouletteRow1 = oneto18(), first12(), red_bg_white_texts(1), black_bg_white_texts(2), red_bg_white_textsn(3)
rouletteRow2 = oneto18(), first12(), black_bg_white_texts(4), red_bg_white_texts(5), black_bg_white_textsn(6)
rouletteRow3 = even(), first12(), red_bg_white_texts(7), black_bg_white_texts(8), red_bg_white_textsn(9)
rouletteRow4 = even(), first12(), black_bg_white_texts(10), black_bg_white_text(11), red_bg_white_textn(12)
rouletteRow5 = red(), second12(), black_bg_white_texts(13), red_bg_white_text(14), black_bg_white_textn(15)
rouletteRow6 = red(), second12(), red_bg_white_texts(16), black_bg_white_text(17), red_bg_white_textn(18)
rouletteRow7 = black(), second12(), red_bg_white_texts(19), black_bg_white_text(20), red_bg_white_textn(21)
rouletteRow8 = black(), second12(), black_bg_white_texts(22), red_bg_white_text(23), black_bg_white_textn(24)
rouletteRow9 = odd(), third12(), red_bg_white_texts(25), black_bg_white_text(26), red_bg_white_textn(27)
rouletteRow10 = odd(), third12(), black_bg_white_texts(28), black_bg_white_text(29), red_bg_white_textn(30)
rouletteRow11 = nineteento36(), third12(), black_bg_white_texts(31), red_bg_white_text(32), black_bg_white_textn(33)
rouletteRow12 = nineteento36(), third12(), red_bg_white_texts(34), black_bg_white_text(35), red_bg_white_textn(36)
twoTo1 = spaceb(), twoto1(), twoto1(), twoto1()
