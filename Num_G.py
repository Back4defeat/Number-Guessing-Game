#Number Guessing game
import random
#Greet user and ask for difficulty
Guessing=False
chances=None
User=input('Whats your name? ').strip()
Dif={
    "easy":10,
    "normal":5,
    "hard":3
}
def diff_check():
    global U_Dif
    global chances
    global Guessing

    while chances is None:
        print("Choose A difficulty")
        for x in Dif:
            print(f"{x} (chances:{Dif[x]})")
        U_Dif=input().strip().lower()
        if U_Dif in Dif:
            chances=Dif[U_Dif]
            Guessing=True
            break
        else:
             print("Not a valid option")
             continue
#Update a chances var acording to diffuculty
print(f"Hello {User}, I am going to think of a Number between 1 and 100")
diff_check()


Number=random.randrange(1,101)

def Newgame():
         global Guessing
         global chances
         global Number
         New_game=None
         Guessing=False

         while New_game is None:
            New_game=input("Would you like to try again? (Y/N): ").upper().strip()
            choices=["Y","N"]
            if New_game in choices:
                if New_game==choices[0]:
                    Number=random.randrange(1,101)
                    Guessing=True
                    chances=None
                    diff_check()
                        
                elif New_game==choices[1]:
                    print("Until Next time then!")
            else:
                New_game=None
                print("Not a valid option")
                continue

def Game():
        global Guessing
        global chances
        global U_Dif
        Guess_invalid=True
        while Guess_invalid:
                Guess= input("Pick a Number between 1-100: ")
                try:
                    Guess = int(Guess)
                except ValueError:
                    print("Not a Number")
                    continue

                if Guess<1:
                     print("Guess to low")
                elif Guess>100:
                     print("Guess to high")
                else:
                     Guess_invalid=False

        if Guess!=Number:
             chances-=1
           
        if chances>0:
            if Guess>Number:
                print("The number is lower")
                print(f"You have {chances} chances left")
                Guess_invalid=True
            elif Guess<Number:
                print("The Number is Higher")
                print(f"You have {chances} chances left")
                Guess_invalid=True
            elif Guess==Number:
                print(f"You guessed The Number in {Dif[U_Dif]-chances+1} Attempts! The Number was {Number}")
                Newgame()
        else:
            Guessing=False
            print("You have no more chances")
            print(f"The number was {Number}")
            print(f"Better Luck Next Time {User}")
            Newgame()

#Choose a random number between 1-100 store in var

while Guessing:
     Game()
#ask for user guess until number reached else chances-1


#Ask if user wants to play again.
