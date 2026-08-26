import random

user_wins = 0
computer_wins = 0

options = ["rock", "paper", "scissors"]

while True:
    user_input = input("type your answer rock/paper/scissors or type 'exit' to quit: ").lower()
    if user_input == "exit":
        break


    if user_input not in options:
        continue

    random_number = random.randint(0, 2)
    #rock: 0, paper: 1, scissors: 2
    computer_input = options[random_number]
    print("computer picked", computer_input + ".")

    if user_input == "rock" and computer_input == "scissors":
        print("You win!")
        user_wins += 1
   
    elif user_input == "scissors" and computer_input == "paper":
        print("you win!")
        user_wins += 1

    elif user_input == "paper" and computer_input =="rock": 
        print("you win!")
        user_wins += 1
    

    else:
        print("you lost!")
        computer_wins += 1

print("you won", user_wins, "times.")
print("computer won", computer_wins, "times.")
print("goodbye!")







