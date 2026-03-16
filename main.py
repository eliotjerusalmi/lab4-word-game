
from typing import List, Tuple


def validate_guess(guess: str) -> bool:
    """
    Validate that guess is a single alphabetic character.
    
    Returns:
        bool: True if valid, False otherwise
    """
    return len(guess) == 1 and guess.isalpha()

mode = input("Choose mode: (1) Play yourself  (2) Auto Play: ")
import random

guessed_letters = []

alphabet = "abcdefghijklmnopqrstuvwxyz"

words = ["apple", "banana", "orange", "grape", "melon"]

secret_word = random.choice(words)

print("Secret word chosen")

for letter in alphabet:

    print("Computer guesses:", letter)

    guessed_letters.append(letter)

    if letter in secret_word:
        print("Correct!")

    if all(l in guessed_letters for l in secret_word):
        print("The computer found the word:", secret_word)
        break

def update_game_state(
    secret_word: str,
    guessed_letters: List[str],
    guess: str,
    lives: int
) -> Tuple[List[str], int]:
    """
    Update game state after a guess.
    
    Assumes guess is already validated as a single letter.
    Duplicate guesses return early without penalty.
    Normalizes to lowercase for comparison.

    Parameters:
        secret_word (str): the word to guess
        guessed_letters (List[str]): letters already guessed (lowercase)
        guess (str): the new guessed letter (will be normalized)
        lives (int): remaining lives

    Returns:
        Tuple[List[str], int]: updated guessed letters and lives
    """
    guess_lower = guess.lower()
    secret_lower = secret_word.lower()
    
    # avoid duplicate guesses
    if guess_lower in guessed_letters:
        return guessed_letters.copy(), lives

    # create new guessed letters list (immutability)
    new_guessed_letters = guessed_letters + [guess_lower]

    # determine if guess is correct
    is_correct = guess_lower in secret_lower

    new_lives = lives if is_correct else lives - 1

    return new_guessed_letters, new_lives

# auto player mode 
guessed_letters = []

alphabet = "abcdefghijklmnopqrstuvwxyz"

for letter in alphabet:
    if letter not in guessed_letters:
        guessed_letters.append(letter)
        print("Computer guesses:", letter)
