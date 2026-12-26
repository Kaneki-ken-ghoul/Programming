from os import system
from random import randint
import sys

def gameLogic(gameVarList):
    randNumber = randint(1, 100)
    tries = gameVarList[1]
    print("tries", tries)
    usrNum = ""

    while tries != 0:
        usrNum = int(input("Guess The Number now UwU) : "))
        if randNumber ==  usrNum:
            print("Congratulations you guessed the correct number !! Yaay!!\n\n")
            print("Going back to Main Menu")
            mainMenu(gameVarList)
        else:
            tries -= 1
            diff = abs(randNumber - usrNum)
            
            if tries == 5:
                print("5 tries left!!")
            elif tries == 2:
                print("2 tries left !!!")

            if diff <= 5:
                print("Hot!")
            elif diff <= 8:
                print("Warm!")
            elif diff <= 10:
                print("Luke Warm!")
            elif diff <= 15:
                print("Cold!")
            else:
                print("Freezing !!")

    print("All Tries exhaused you Loose TwT)\n\n")
    print("Going back to Main Menu")
    mainMenu(gameVarList)


def difficultyMenu():
    print("Choose your difficulty: -")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    print("4. Return to Main Menu")

def mainMenu(gameVarList):
    game = 0
    while True:
        print("WELCOME TO NUMBER GUESSER")
        print("1. Play")
        print("2. Exit")

        game = int(input("Enter your choice:"))

        if game == 1:
            menu(gameVarList)
        elif game == 2:
            print("Exiting Game !")
            sys.exit(0)
        else:
            system("clear")
            print("Enter the number corresponding to your choice.")

def menu(gameVarList):
    lvl = 0
    difficultyMenu()
    while True:
        lvl = int(input("Enter difficulty lvl: "))
        gameVarList[0] = lvl
        if lvl == 1:
            print("Difficulty Level EASY:")
            gameVarList[1] = 20
            gameLogic(gameVarList)
        elif lvl == 2:
            print("Difficulty Level MEDIUM:")
            gameVarList[1] = 15
            gameLogic(gameVarList)
        elif lvl == 3:
            print("Difficulty Level HARD:")
            gameVarList[1] = 10
            gameLogic(gameVarList)
        elif lvl == 4:
            print("Returning to Main Menu")
            system("clear")
            gameVarList = [0, 0]
            mainMenu(gameVarList)
        else:
            print("Wrong Input. The inputs must be numbers corresponding to your choice.")
            gameVarList = [0, 0]
            system("clear")
            difficultyMenu()

def main():
    
# Game variable List --> 
#        [0] Usr Level choice, 
#        [1] Number of tries based on difficulty level

    gameVarList = [0, 0]
    mainMenu(gameVarList)

if __name__ == "__main__":
    main()
