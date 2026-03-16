# My Original Thinking

## States of the game
- Start of the game
- Player guessing letters
- Word partially revealed
- Player wins (word fully guessed)
- Player loses (no attempts left)

## Variables required
- secret_word
- guessed_letters
- attempts_left
- player_guess
- word_display

## Rules and invariants
- The player guesses one letter at a time
- If the letter is correct, it is revealed in the word
- If the letter is incorrect, attempts decrease
- The game ends when the word is guessed or attempts reach zero
- Letters already guessed should not count again

## Possible bugs and edge cases
- Player enters more than one letter
- Player enters numbers or symbols
- Player repeats the same letter
- Uppercase vs lowercase letters
- Empty input


# CoPilot Suggestions

Copilot suggested using a random word from a list and storing guessed letters in a set or list. It also suggested validating user input and checking win conditions after each guess.


# 'app states'
copilot underestimate the creation of the game. it only suggets me the big parts of the game whitout thinking abour all the details the game needs. 
What happens at the very beginning? You mentioned "Start of the game"—but what specifically needs to occur? Does the player see anything? Do they make any choices?

You have "Word partially revealed"—but is that actually a distinct state, or is it just what happens during the "Player guessing letters" state? Think about what changes between one moment and the next.

# 'app variables'
What's the core thing you're trying to hide from the player?
How will the player know their progress?
Tracking wrong guesses: You mentioned attempts_left.
The player's current action: 
game limits: 

# 'app rules and variantes '
On your rules:

"If the letter is correct, it is revealed in the word"—But should all instances of that letter appear at once, or just one? Think about how Hangman is actually played.

"If the letter is incorrect, attempts decrease"—But what if the player enters something that's not a valid letter? Does that cost an attempt, or should it not?

"Letters already guessed should not count again"—Good, but what should happen if they try? Should we reject it silently, warn them, or let them waste an attempt?

On invariants (properties that should always be true):

How many letters can the word have? Is there a minimum? A maximum?

Can the word have repeated letters? How does that affect revealing?

What characters are allowed? Only A-Z? What about accented letters or special characters?

Attempts: What's a reasonable starting number? Why that number?

Win/Lose conditions: You said "word fully guessed" wins and "no attempts left" loses—but what if the player guesses the last letter and it's their last attempt? Which happens first?

# 'app bugs'
Input validation bugs:

What if the player enters nothing (empty input)? What should happen?

What if they enter multiple letters at once (like "AE")? Is that a bug or a feature you allow?

What about uppercase vs. lowercase? If the word is "HELLO" and they guess "h", should it work? Do you normalize them?

Non-alphabetic characters? What if they enter "1", "@", or a space? The game crashes? Ignores it? Costs an attempt?

Game logic bugs:

What if the word has repeated letters like "LETTER"? When they guess "E", does it reveal all three E's, or could there be a bug where only one appears?

Duplicate guesses: You mentioned this—but if they guess "A" twice, does the code check before decrementing attempts, or after? The order matters.

Win condition timing: If the last letter reveals the final missing letter, does the player see the complete word before the "You won!" message?
Empty word list: What if your word list is empty, or the random.choice() fails?
Data/state bugs:
Display synchronization: If you show the word as "_ _ R D", and it gets updated incorrectly, who's responsible? The display function or the state tracker?
Leaked state: If the player plays twice in one program run, do old guessed letters carry over from game 1 to game 2?


# autoplayer assignment:

Idea:
the user need to be abble to choose if hr want to play auto mode or classique mode 
 it will guess the letters that has the more chances to be in the word
 first the game as to aks if it going to be auto game or not
 Strategy:
Use frequency order: E A R I O T N S
