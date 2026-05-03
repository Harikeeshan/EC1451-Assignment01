import random

def update_score(current_score, new_score):
    return current_score + new_score

def display_player(name, score, wins):
    print("Player Dashboard")
    print(f"Name: {name}\n Score: {score}\n Wins: {wins}")

# Number Guessing Game
def number_guessing_game(difficulty):
    if difficulty == "1":  # Easy
        low, high = 1, 50
        attempts = None
    elif difficulty == "2":  # Medium
        low, high = 1, 100
        attempts = 10
    elif difficulty == "3":  # Hard
        low, high = 1, 500
        attempts = 5
    else:
        print("Invalid difficulty!")
        return False

    number = random.randint(low, high)
    print(f"\nGuess a number between {low} and {high}")

    if attempts == 0:
        guess = -1
        while guess != number:
            guess_input = input("Enter your guess: ")

            if not guess_input.isdigit():
                print("Invalid input! Enter a number.")
                continue

            guess = int(guess_input)

            if guess > number:
                print("Too high!")
            elif guess < number:
                print("Too low!")

        print("You guessed the number!")
        return True

    # -------- Limited Attempts --------
    else:
        for tries in range(attempts):
            guess_input = input("Enter your guess: ")

            if not guess_input.isdigit():
                print("Invalid input! Enter a number.")
                continue

            guess = int(guess_input)

            if guess == number:
                print("You guessed the number!")
                return True
            elif guess > number:
                print("Too high!")
            else:
                print("Too low!")

            print(f"Attempts left: {attempts - tries - 1}")

        print(f"Out of attempts! The number was {number}")
        return False

# Word Guessing Game
def word_guessing_game():
    words = ["cat", "dog", "python", "spear"]
    word = random.choice(words)

    revealed = ["_"] * len(word)

    print("\nWord Guessing Game")
    print("Word:", " ".join(revealed))

    for attempt in range(5):
        guess = input("Guess the word: ").lower()

        if not guess.isalpha():
            print("Only letters allowed!")
            continue

        # positions
        for i in range(len(word)):
            if i < len(guess) and guess[i] == word[i]:
                revealed[i] = word[i]

        print("Word:", " ".join(revealed))

        if "".join(revealed) == word:
            print("You guessed the word!")
            return True

        print(f"Attempts left: {5 - attempt - 1}")

    print(f"You lost! The word was '{word}'")
    return False

# Code Breaker Game
def code_breaker_game():
    code = [str(random.randint(0, 9)) for _ in range(4)]
    attempts = 10

    print("\nCode Breaker Game")
    print("Guess the 4-digit code")

    while attempts > 0:
        guess = input("Enter 4-digit code: ")

        if len(guess) != 4 or not guess.isdigit():
            print("Invalid input! Enter exactly 4 digits.")
            continue

        if list(guess) == code:
            print("You broke the code!")
            return True

        # Hints
        correct_place = 0
        wrong_place = 0

        for i in range(4):
            if guess[i] == code[i]:
                correct_place += 1
            elif guess[i] in code:
                wrong_place += 1

        print(f"{correct_place} digit(s) correct and in the right place")
        print(f"{wrong_place} digit(s) correct but in wrong place")

        attempts -= 1
        print(f"Attempts left: {attempts}")

    print(f"You lost! The code was {''.join(code)}")
    return False

# Menu
def main_menu():
    print("Welcome to Python Guess Game!!")
    print("1. Number Guessing Game\n2. Word Guessing Game\n3. Code Breaker Game\n4. View Score\n5. Exit\n")

def main():
    name = input("Enter your name: ")
    score = 0
    wins = 0

    while True:
        main_menu()
        choice = input("Select an option: ")

        if choice == "1":
            print("\nSelect Difficulty:")
            print("1. Easy")
            print("2. Medium")
            print("3. Hard")
            difficulty = input("Choose difficulty: ")

            if number_guessing_game(difficulty):
                score = update_score(score, 10)
                wins += 1

        elif choice == "2":
            if word_guessing_game():
                score = update_score(score, 15)
                wins += 1

        elif choice == "3":
            if code_breaker_game():
                score = update_score(score, 20)
                wins += 1

        elif choice == "4":
            display_player(name, score, wins)

        elif choice == "5":
            print("Thanks for playing! Goodbye!")
            break

        else:
            print("Invalid choice! Please try again.")

# Execution
main()