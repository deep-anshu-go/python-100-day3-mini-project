import random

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

printrps = [rock, paper, scissors]

cpu_choice = random.randint(0, 2)

# Get user input
user_input = input('''Type "rock" for Rock
Type "paper" for Paper
Type "scissors" for Scissors\n''').lower()

if user_input == "rock":
    user_choice = 0
elif user_input == "paper":
    user_choice = 1
elif user_input == "scissors":
    user_choice = 2
else:
    user_choice = 3

print("You chose:")
print(printrps[user_choice])

print("CPU chose:")
print(printrps[cpu_choice])

list = ["rock", "paper", "scissors"]
cpu_input = list[cpu_choice]

if(user_choice != 3):
   if((user_input == "rock" and cpu_input == "paper") or (user_input == "paper" and cpu_input == "scissors") or (user_input == "scissors" or cpu_input == "rock")):
       print("CPU wins 🤖")
   elif((user_input == "rock" and cpu_input == "scissors") or (user_input == "paper" and cpu_input == "rock") or (user_input == "scissors" and cpu_input == "paper")):
       print("You win 🏆")
   else:
       print("It's a tie!")
else:
    print("Invalid choice! Please type rock, paper, or scissors.")
