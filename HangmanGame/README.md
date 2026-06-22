# Hangman Game

## 1. Project Title
Hangman Game

## 2. Abstract
A text-based Hangman game implemented in Python. It selects a random word from a predefined list and challenges the player to guess letters while limiting incorrect attempts.

## 3. Introduction
Hangman is a classic word-guessing game where players reveal a hidden word by guessing letters. This project uses Python functions, loops, lists, strings, and the random module to provide an interactive console experience.

## 4. Objectives
- Build a fully functional text-based Hangman game.
- Use a predefined list of at least 10 words.
- Randomly select one word per game.
- Allow one-letter guesses and validate player input.
- Display progress with underscores for hidden letters.
- Limit incorrect guesses to 6.
- Track and prevent duplicate guesses.
- Offer repeated rounds until the player chooses to stop.

## 5. Problem Statement
Create a Hangman game that is easy to play in the terminal, handles invalid input gracefully, protects against duplicate guesses, and provides clear win/loss feedback.

## 6. Technologies Used
- Python 3
- Python Standard Library
  - `random`
  - `sys`

## 7. System Requirements
- Python 3.7 or higher
- Terminal / command prompt access
- No third-party packages needed

## 8. Algorithm
1. Create a list of predefined words.
2. Randomly choose one word for the current round.
3. Initialize guessed letters and incorrect guess counter.
4. Display the current word progress using underscores.
5. Prompt the player to enter a single letter.
6. Validate input for length, alphabetic character, and duplicates.
7. If the guess is correct, reveal matching letters.
8. If incorrect, increment the attempt counter.
9. Repeat until the word is fully guessed or attempts run out.
10. Display win or loss message.
11. Prompt the player to play again.

## 9. Flowchart Explanation
- Start the game.
- Display welcome text.
- Choose a random word.
- Enter the guessing loop.
- Validate the player's guess.
- Update guessed letters and attempts.
- Check for win condition.
- If won, show congratulatory message.
- If attempts are exhausted, show the correct word.
- Ask whether to play again.
- End game when player declines.

## 10. Complete Python Source Code
See `hangman_game.py`.

## 11. Code Explanation
- `WORD_LIST`: Stores the predefined list of words.
- `MAX_INCORRECT_GUESSES`: Defines the guess limit.
- `select_random_word()`: Randomly selects one word from the list.
- `display_progress()`: Builds the display string with guessed letters and underscores.
- `get_valid_guess()`: Prompts for and validates letter input.
- `play_hangman()`: Executes one round of game logic.
- `ask_to_play_again()`: Handles replay logic.
- `main()`: Runs repeated rounds and tracks score.

## 12. Sample Input and Output
Sample interaction:
```
==== Hangman Game ====

Welcome to Hangman! Guess the word one letter at a time.
You have 6 incorrect attempts available.

Word: _ _ _ _ _ _
Guessed letters: None
Remaining incorrect attempts: 6
Enter a letter to guess: p
Good job! 'p' is in the word.

Word: p _ _ _ _ _
Guessed letters: p
Remaining incorrect attempts: 6
Enter a letter to guess: x
Sorry, 'x' is not in the word.

Word: p _ _ _ _ _
Guessed letters: p, x
Remaining incorrect attempts: 5
...
Congratulations! You guessed the word: python
Would you like to play again? (y/n): n

Thank you for playing Hangman. Goodbye!
```

## 13. DSA Concepts Used
- Lists for storing the word bank.
- Sets for tracking guessed letters efficiently.
- Strings for word processing and display.
- Loops for repeated input and game progression.

## 14. Time and Space Complexity Analysis
- Time complexity: O(N * M) per round, where N is the length of the word and M is the number of guesses, due to progress checks and validation.
- Space complexity: O(N + M), storing the word, guessed letters, and display progress.

## 15. Testing Results
- Correct letters reveal properly.
- Incorrect guesses decrement remaining attempts.
- Duplicate guesses are rejected.
- Non-letter input is handled.
- Multi-round play works.
- Keyboard interrupts are handled gracefully.

## 16. Advantages
- Simple and accessible console gameplay.
- Robust input validation.
- Reusable functions support maintainability.
- No external dependencies required.

## 17. Limitations
- Word list is fixed and not loaded from external files.
- Game only accepts single-letter guesses, not whole-word guesses.
- Visual hangman drawing is not included.

## 18. Future Enhancements
- Add difficulty levels and categories.
- Load words from a file or API.
- Add ASCII art for hangman states.
- Support multi-letter or whole-word guesses.
- Add a graphical interface using Tkinter or PyGame.

## 19. Conclusion
This Hangman Game project demonstrates Python fundamentals through a playable command-line game. It uses functions, loops, input validation, and exception handling to create a reliable experience.

## 20. GitHub README.md
This file serves as the `README.md` for the GitHub repository.

## 21. LinkedIn Project Description
Hangman Game is a Python console application that randomly selects a word from a predefined list and challenges users to guess letters with a limit of six incorrect attempts. It includes input validation, duplicate guess tracking, replay support, and clear win/loss feedback.

## 22. Resume Project Description
Built a Python-based Hangman game featuring random word selection, input validation, duplicate guess prevention, and multi-round gameplay. Implemented modular functions, exception handling, and user feedback for a robust terminal experience.

## 23. Viva Questions and Answers
Q1: What data structures are used?
A1: A list for the word bank and a set for guessed letters.

Q2: How does the game prevent duplicate guesses?
A2: It checks the set of guessed letters before accepting a new guess.

Q3: How is input validation handled?
A3: The code validates length, alphabetic characters, and duplicate entries, and catches keyboard interrupts.

Q4: What happens when the player runs out of attempts?
A4: The game ends, displays a losing message, and reveals the correct word.

Q5: Can the player play again?
A5: Yes, the game prompts the user to continue after each round.
