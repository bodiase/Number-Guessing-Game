import random

def number_guessing_game():
    """A simple number guessing game where the player guesses a number between 1-100."""
    
    # Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10
    
    print("Welcome to the Number Guessing Game!")
    print(f"I'm thinking of a number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess it.")
    print("-" * 40)
    
    while attempts < max_attempts:
        # Get player's guess
        try:
            guess = input(f"Enter your guess (attempt {attempts + 1}/{max_attempts}): ")
            guess = int(guess)
            
            # Validate input range
            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue
                
        except ValueError:
            print("Please enter a valid number.")
            continue
        
        attempts += 1
        
        # Check the guess
        if guess == secret_number:
            print(f"\n🎉 Congratulations! You guessed it in {attempts} attempts!")
            print(f"The number was {secret_number}.")
            return True
        elif guess < secret_number:
            print("📈 Too low! Try a higher number.")
        else:
            print("📉 Too high! Try a lower number.")
        
        # Show remaining attempts
        remaining = max_attempts - attempts
        if remaining > 0:
            print(f"Attempts remaining: {remaining}")
        print()
    
    # Player ran out of attempts
    print(f"\n😔 Game Over! You ran out of attempts.")
    print(f"The number was {secret_number}.")
    return False

def play_again():
    """Ask if the player wants to play again."""
    while True:
        response = input("Would you like to play again? (yes/no): ").lower().strip()
        if response in ['yes', 'y']:
            return True
        elif response in ['no', 'n']:
            return False
        else:
            print("Please enter 'yes' or 'no'.")

def main():
    """Main game loop."""
    print("=" * 50)
    print("🎯 NUMBER GUESSING GAME")
    print("=" * 50)
    
    while True:
        number_guessing_game()
        
        if not play_again():
            print("\nThanks for playing! Goodbye! 👋")
            break
        
        print("\n" + "=" * 50)

if __name__ == "__main__":
    main()
