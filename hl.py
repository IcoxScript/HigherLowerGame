import random as rand 

# Game 
def game(limit): 

    # Random number generator
    randInt1 = rand.randint(0, limit)
    randInt2 = rand.randint(0, limit)

    # Holding the result
    if(randInt1 == randInt2):
        answer = 'Jackpot'
    elif(randInt1 > randInt2):
        answer = 'Lower'
    else:
        answer = 'Higher'

    # Input & Final output 
    print(f"NUMBER: {randInt1}")
    print("\n[J] Jackpot\n[H] Higher\n[L] Lower") 
    inference = input("\nSelect (J, H or L): ")
    if(inference[0].upper() == answer[0]): 
        print("YOU WON!")
        if(answer[0] == 'L' or answer[0] == 'H'):
            print(f"{randInt2} is {answer} than {randInt1}")
        else:
            print("Jackpot!! You guessed the number!!")
    else:
        print("YOU LOOSE!")
        if(answer[0] == 'L' or answer[0] == 'H'):
            print(f"The number was: {randInt2}\nBetter luck next time!")
        else:
            print("It was a Jackpot...\nBetter luck next time...")

# Welcome
print("\nWelcome to Higher Lower game!")

while(True):
# Menu

    print("\nDIFFICULTY      RANGE") 
    print("[1] Easy       [0,10]") 
    print("[2] Medium     [0,100]") 
    print("[3] Hard       [0,1000]") 

    try:
        difficulty = int(input("\nSelect (1, 2 or 3): "))
        if(difficulty == 1):
            print("\nDifficulty set to 1: Easy")
            game(10)
        elif(difficulty == 2):
            print("\nDifficulty set to 2: Medium")
            game(100)
        elif(difficulty == 3):
            print("\nDifficulty set to 3: Hard")
            game(1000)
        else:
            print("\nInvalid number. Try again!")
        
        play = input("\nPlay again?\n[Y] Yes\n[N] No\nSelect (Y/N): ")
        if(play[0].upper() == 'Y'):
            pass
        elif(play[0].upper() == 'N'):
            print("Good Bye...")
            break
        else:
            print("Invalid Response only YES or NO (Y/N)")
    except ValueError:
        print("This stream only accepts numbers. Try again!")
