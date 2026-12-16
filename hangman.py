
import random

# Five predefined words
words = ["python", "computer", "program", "developer", "coding"]

# Select a random word
secret_word = random.choice(words)

# Store correctly guessed letters
guessed_letters = []

# Maximum incorrect guesses
max_attempts = 6
wrong_guesses = 0

print("=" * 40)
print("       WELCOME TO HANGMAN GAME")
print("=" * 40)

print("\nGuess the hidden word one letter at a time!")
print("You have only 6 incorrect guesses.")

# Main game loop
while wrong_guesses < max_attempts:

    # Display the current word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Wrong guesses:", wrong_guesses)
    print("Attempts remaining:", max_attempts - wrong_guesses)

    # Check whether the player has won
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You guessed the word!")
        print("The word was:", secret_word)
        break

    # Get user input
    guess = input("\nEnter a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    # Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    # Check the guessed letter
    if guess in secret_word:
        guessed_letters.append(guess)
        print("Correct guess!")
    else:
        wrong_guesses += 1
        guessed_letters.append(guess)
        print("Wrong guess!")

# Check losing condition
if wrong_guesses == max_attempts:
    print("\nGame Over!")
    print("The correct word was:", secret_word)

print("\nThanks for playing Hangman!")
