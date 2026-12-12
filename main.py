"""
InternCircle - Project 02
Number Guessing Game & Word Counter

Requirements:
- Python 3.10+
- Uses only Python standard-library modules.
"""

import random
import string
from collections import Counter
from pathlib import Path


# ---------- Terminal styling ----------
RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[96m"
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
MAGENTA = "\033[95m"


def heading(title):
    """Display a consistent section heading."""
    print(f"\n{CYAN}{BOLD}{'═' * 52}{RESET}")
    print(f"{BOLD}{title.center(52)}{RESET}")
    print(f"{CYAN}{'═' * 52}{RESET}")


def pause():
    input(f"\n{YELLOW}Press Enter to return to the main menu...{RESET}")


# ---------- Number Guessing Game ----------
def play_game(best_score):
    heading("NUMBER GUESSING GAME")
    print("I'm thinking of a number between 1 and 100.")
    print("You have 10 attempts to guess it.")
    print(f"{MAGENTA}Scoring: 100 points - 10 for each wrong guess.{RESET}")

    secret_number = random.randint(1, 100)
    max_attempts = 10
    attempts_used = 0
    won = False

    while attempts_used < max_attempts:
        remaining = max_attempts - attempts_used
        raw_guess = input(
            f"\n{BLUE}Attempt {attempts_used + 1}/{max_attempts} "
            f"(remaining: {remaining}) - Enter your guess: {RESET}"
        ).strip()

        # Invalid entries do not consume an attempt.
        try:
            guess = int(raw_guess)
        except ValueError:
            print(f"{RED}Please enter a whole number, such as 42.{RESET}")
            continue

        if not 1 <= guess <= 100:
            print(f"{RED}Your guess must be between 1 and 100.{RESET}")
            continue

        attempts_used += 1

        if guess == secret_number:
            won = True
            score = max(0, 100 - (attempts_used - 1) * 10)
            print(f"\n{GREEN}{BOLD}Correct! You guessed the number!{RESET}")
            print(f"You used {attempts_used} valid attempt(s).")
            print(f"{GREEN}{BOLD}Your score: {score}/100{RESET}")

            if score > best_score:
                best_score = score
                print(f"{YELLOW}New best score! Congratulations!{RESET}")
            break
        elif guess < secret_number:
            print(f"{YELLOW}Too low! Try a higher number.{RESET}")
        else:
            print(f"{YELLOW}Too high! Try a lower number.{RESET}")

        print(f"Attempts remaining: {max_attempts - attempts_used}")

    if not won:
        print(f"\n{RED}Game over! You ran out of attempts.{RESET}")
        print(f"The secret number was {secret_number}.")
        print("Your score: 0/100")

    print(f"\n{MAGENTA}Best score this session: {best_score}/100{RESET}")
    return best_score


# ---------- Word Counter ----------
def count_words(path):
    """Read a UTF-8 text file and return its word-frequency Counter."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()
    except FileNotFoundError:
        print(f"\n{RED}File not found: {path}{RESET}")
        print("Check the filename and make sure the file is in the project folder.")
        return None
    except OSError as error:
        print(f"\n{RED}Could not read the file: {error}{RESET}")
        return None

    # Remove punctuation, then split the text into words.
    cleaned_text = text.translate(str.maketrans("", "", string.punctuation))
    words = cleaned_text.split()
    return Counter(words)


def word_counter_tool():
    heading("WORD COUNTER")
    print("Enter the name or path of a UTF-8 text file.")
    print("Tip: sample.txt is included with this project.")

    file_path = input(f"\n{BLUE}File path [sample.txt]: {RESET}").strip()
    if not file_path:
        file_path = "sample.txt"

    counts = count_words(file_path)
    if counts is None:
        return

    total_words = sum(counts.values())
    unique_words = len(counts)

    print(f"\n{GREEN}{BOLD}WORD ANALYSIS RESULTS{RESET}")
    print(f"{'Total words':<22}: {total_words}")
    print(f"{'Unique words':<22}: {unique_words}")

    if not counts:
        print(f"\n{YELLOW}The file is empty or contains no words.{RESET}")
        return

    print(f"\n{CYAN}{BOLD}{'TOP 10 MOST COMMON WORDS'}{RESET}")
    print(f"{'Rank':<8}{'Word':<25}{'Count':>8}")
    print("-" * 41)

    for rank, (word, frequency) in enumerate(counts.most_common(10), start=1):
        print(f"{rank:<8}{word:<25}{frequency:>8}")


# ---------- Main Menu ----------
def main():
    best_score = 0

    while True:
        heading("PYTHON TOOLKIT")
        print(f"{CYAN}       NUMBER GAME & WORD COUNTER{RESET}\n")
        print(f"  {GREEN}1.{RESET}  Play Number Guessing Game")
        print(f"  {GREEN}2.{RESET}  Count Words in a Text File")
        print(f"  {GREEN}3.{RESET}  Exit")

        choice = input(f"\n{YELLOW}Choose an option (1-3): {RESET}").strip()

        if choice == "1":
            best_score = play_game(best_score)
            pause()
        elif choice == "2":
            word_counter_tool()
            pause()
        elif choice == "3":
            print(f"\n{GREEN}Thank you for using Python Toolkit. Goodbye!{RESET}")
            break
        else:
            print(f"\n{RED}Invalid choice. Please enter 1, 2, or 3.{RESET}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram closed by user. Goodbye!")
