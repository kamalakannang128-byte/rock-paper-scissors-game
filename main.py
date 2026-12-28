import random

choices = ["rock", "paper", "scissors"]
user_score = 0
computer_score = 0

print("Rock Paper Scissors Game")
print("Type 'exit' to stop\n")

while True:
    user = input("Rock / Paper / Scissors: ").lower()

    if user == "exit":
        break

    if user not in choices:
        print("Please enter a valid choice")
        continue

    computer = random.choice(choices)
    print(f"Computer: {computer}")

    if user == computer:
        print("It's a Draw!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You Win!")
        user_score += 1
    else:
        print("Computer Wins!")
        computer_score += 1

    print(f"Score - You: {user_score} | Computer: {computer_score}\n")

print("Game Over!")
print(f"Final Score - You: {user_score} | Computer: {computer_score}")
