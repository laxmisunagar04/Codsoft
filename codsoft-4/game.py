import random

def play_game():
    print("\n====== Rock-Paper-Scissors Game ======\n")
    user_score = 0
    computer_score = 0

    while True:
        # User Input
        user_choice = input("Enter your choice (rock, paper, scissors): ").lower()
        if user_choice not in ["rock", "paper", "scissors"]:
            print("Invalid choice! Please choose rock, paper, or scissors.")
            continue

        # Computer Selection
        computer_choice = random.choice(["rock", "paper", "scissors"])
        print(f"Computer chose: {computer_choice}")

        # Game Logic
        if user_choice == computer_choice:
            print("It's a tie!")
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "scissors" and computer_choice == "paper") or \
             (user_choice == "paper" and computer_choice == "rock"):
            print("🎉 You win this round!")
            user_score += 1
        else:
            print("😢 Computer wins this round!")
            computer_score += 1

        # Score Tracking
        print(f"Score -> You: {user_score} | Computer: {computer_score}")

        # Play Again
        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("\n===== Final Score =====")
            print(f"You: {user_score} | Computer: {computer_score}")
            if user_score > computer_score:
                print("🏆 Congratulations! You are the overall winner!")
            elif user_score < computer_score:
                print("💻 Computer wins overall! Better luck next time!")
            else:
                print("🤝 It's an overall tie!")
            break

# Run the game
if __name__ == "__main__":
    play_game()
