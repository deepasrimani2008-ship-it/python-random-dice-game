import random
print("Welcome to the Dice Game!")
print("You will play against the computer. Highest roll wins.")
player_score = 0
computer_score = 0
rounds = int(input("Enter number of rounds you want to play: "))
for i in range(1, rounds + 1):
    input(f"\nRound {i}: Press Enter to roll your dice...")
    player_roll = random.randint(1, 6)
    computer_roll = random.randint(1, 6)
    print("You rolled:", player_roll)
    print("Computer rolled:", computer_roll)
    if player_roll > computer_roll:
        print("You win this round!")
        player_score += 1
    elif player_roll < computer_roll:
        print("Computer wins this round!")
        computer_score += 1
    else:
        print("This round is a tie!")
print("\nFinal Scores:")
print("You:", player_score)
print("Computer:", computer_score)
if player_score > computer_score:
    print("Congratulations! You won the game!")
elif player_score < computer_score:
    print("Computer won the game! Better luck next time.")
else:
    print("The game is a tie!")
