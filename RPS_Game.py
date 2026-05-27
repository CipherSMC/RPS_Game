import random

# ASCII art for each choice
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

choices = [rock, paper, scissors]
names = ["Rock", "Paper", "Scissors"]

# Get user input
user_choice = int(input("Choose: 0 = Rock, 1 = Paper, 2 = Scissors\n"))

# Validate input
if user_choice not in [0, 1, 2]:
    print("Invalid choice. You lose!")
else:
    print(f"You chose {names[user_choice]}:\n{choices[user_choice]}")

    computer_choice = random.randint(0, 2)
    print(f"Computer chose {names[computer_choice]}:\n{choices[computer_choice]}")

    # Decide winner
    if user_choice == computer_choice:
        print("It's a draw!")
    elif (user_choice == 0 and computer_choice == 2) or \
         (user_choice == 1 and computer_choice == 0) or \
         (user_choice == 2 and computer_choice == 1):
        print("You win!")
    else:
        print("You lose!")
