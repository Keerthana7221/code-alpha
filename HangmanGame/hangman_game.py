import random
import sys

WORD_LIST = [
    "python",
    "hangman",
    "developer",
    "algorithm",
    "function",
    "exception",
    "variable",
    "computer",
    "notebook",
    "interface",
    "iteration",
    "condition"
]
MAX_INCORRECT_GUESSES = 6


def select_random_word(word_list):
    """Return a randomly chosen word from the word list."""
    return random.choice(word_list).lower()


def display_progress(word, guessed_letters):
    """Return the current word progress with underscores for missing letters."""
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)


def get_valid_guess(guessed_letters):
    """Prompt the user and validate a single letter guess."""
    while True:
        try:
            guess = input("Enter a letter to guess: ").strip().lower()
        except (KeyboardInterrupt, EOFError):
            print("\nInput interrupted. Exiting the game.")
            sys.exit(0)

        if len(guess) != 1:
            print("Please enter exactly one letter.")
            continue
        if not guess.isalpha():
            print("Please enter a valid alphabetic character.")
            continue
        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Choose a different letter.")
            continue
        return guess


def play_hangman():
    """Run one round of Hangman game logic."""
    word = select_random_word(WORD_LIST)
    guessed_letters = set()
    incorrect_guesses = 0

    print("\nWelcome to Hangman! Guess the word one letter at a time.")
    print(f"You have {MAX_INCORRECT_GUESSES} incorrect attempts available.")

    while incorrect_guesses < MAX_INCORRECT_GUESSES:
        progress = display_progress(word, guessed_letters)
        print("\nWord:", progress)
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        print(f"Remaining incorrect attempts: {MAX_INCORRECT_GUESSES - incorrect_guesses}")

        guess = get_valid_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in word:
            print(f"Good job! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.")

        if all(letter in guessed_letters for letter in word):
            print("\nCongratulations! You guessed the word:", word)
            return True

    print("\nGame over. You have used all attempts.")
    print("The correct word was:", word)
    return False


def ask_to_play_again():
    """Ask the player if they want to play another round."""
    while True:
        try:
            response = input("Would you like to play again? (y/n): ").strip().lower()
        except (KeyboardInterrupt, EOFError):
            print("\nInput interrupted. Exiting the game.")
            return False

        if response in {"y", "yes"}:
            return True
        if response in {"n", "no"}:
            return False
        print("Please answer with 'y' or 'n'.")


def main():
    """Main entry point for the Hangman game."""
    print("==== Hangman Game ====")
    wins = 0
    losses = 0

    try:
        while True:
            if play_hangman():
                wins += 1
            else:
                losses += 1

            print(f"\nScore: {wins} win(s), {losses} loss(es)")

            if not ask_to_play_again():
                break
    except Exception as err:
        print(f"An unexpected error occurred: {err}")
    finally:
        print("\nThank you for playing Hangman. Goodbye!")


if __name__ == "__main__":
    main()
