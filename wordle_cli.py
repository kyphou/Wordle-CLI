import random

# Load allowed guesses into a list
with open("allowed_words.txt", "r", encoding="utf-8") as file:
    lines = file.read().splitlines()

# Load answers into a list
with open("allowed_answers.txt", "r", encoding="utf-8") as file:
    answer_lines = file.read().splitlines()

# Pick a random target word and cap the game at 6 guesses
SECRET_WORD = random.choice(answer_lines)
MAX_GUESSES = 6

# ANSI escape codes for colors and line-changing
GREEN = "\033[32m"
YELLOW = "\033[33m"
RESET = "\033[0m"
CLEAR_PREV_LINE = "\033[1A\033[2K\r"

# Function to turn text a certain color
def change_color(letter, color):
    return f"{color}{letter}{RESET}"

# Function to take a submitted guess and return it scored on whether placement is correct
def score_guess(guess):
    progress = ["-"] * len(SECRET_WORD)
    guess_used = [False] * len(SECRET_WORD)
    secret_used = [False] * len(SECRET_WORD)

    # The letter matches exactly (green)
    for index, letter in enumerate(guess):
        if SECRET_WORD[index] == guess[index]:
            progress[index] = change_color(guess[index], GREEN)
            guess_used[index] = True
            secret_used[index] = True
        else:
            progress[index] = f"{guess[index]}"
    
    # The letter is in the word (yellow)
    # For each letter in the guess
    for guess_index, guess_letter in enumerate(guess):
        # For each letter in the SECRET_WORD
        for secret_index, secret_letter in enumerate(SECRET_WORD):
            if guess[guess_index] == SECRET_WORD[secret_index] and guess_used[guess_index] != True and secret_used[secret_index] != True:
                progress[guess_index] = change_color(guess[guess_index], YELLOW)
                guess_used[guess_index] = True
                secret_used[secret_index] = True
                break
                    
    return "".join(progress)

# Runs the game
def play_game():
    guesses_used = 0
    had_status_error = False
    
    while guesses_used < MAX_GUESSES:
        # Remove guesses after submission so they don't appear
        guess = input("").strip().lower()
        print(CLEAR_PREV_LINE, end="")

        # Reject wrong-length guesses without using a guess
        if len(guess) != len(SECRET_WORD):
            if had_status_error:
                print(CLEAR_PREV_LINE, end="")
            print(f"Please enter a {len(SECRET_WORD)}-letter word.")
            had_status_error = True
            continue

        # Reject non-legal words without using a guess
        if guess not in lines:
            if had_status_error:
                print(CLEAR_PREV_LINE, end="")
            print("Please enter a valid word.")
            had_status_error = True
            continue

        # Clear error messages after a legal guess is made
        if had_status_error:
            print(CLEAR_PREV_LINE, end="")
            had_status_error = False

        print(score_guess(guess))
        guesses_used += 1

        if (guess == SECRET_WORD):
            print("SOLVED!")
            break
    else:
        print(f"The word was: {SECRET_WORD}")

if __name__ == "__main__":
    play_game()