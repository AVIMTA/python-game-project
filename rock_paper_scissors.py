import random

choices =["Rock","Paper","Scissors"]
computer = random.choice(choices)
player = False
c_score = 0
player_score = 0

while True:
    player = input("Rock, Paper or Scissors? ").capitalize()
    
    if player == computer:
        print("oops!!!, Its a Tie!!")
        
    elif player == "Rock":
        if computer == "Paper":
            print("You Loose!!",computer,"covers",player)
            c_score += 1
        else:
            print("You Win!!",player,"smashes",computer)
            player_score += 1
    
    elif player == "Scissors" :
        if computer == "Paper":
            print("You Win!!",player,"cuts",computer)
            player_score += 1
        else:
            print("you Loose",computer,"smashes",player)
            c_score += 1
            
    elif player == "Paper":
        if computer == "Rock":
            print("You Win!!",player,"covers",computer)
            player_score += 1
        else:
            print("You Loose!!",computer,"cuts",player)
            c_score += 1   
            
    elif player =="END":
        print("Final Score:")
        print("computer:",c_score)
        print("Your Score:",player_score)
        break                     