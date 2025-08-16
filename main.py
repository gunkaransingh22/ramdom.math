import random
option = ["rock","paper","scissors"]
user_choice = input("Choose Rock,Paper,or scissors")
computer_choice = random.choice(option)
print("you chose:", user_choice)
print("computer chose:", computer_choice)
if user_choice == computer_choice:
    print("It's a tie!")
elif user_choice == "rock" and computer_choice == "scissors":
    ("rock smashes scissor! you win!")
elif user_choice == "paper" and computer_choice == "rock":
    print("paper cover rock! You win!")
elif user_choice == "scissors" and computer_choice == "paper":
    print("scissors cuts paper! you win!")
else:
    print("you lose!.")