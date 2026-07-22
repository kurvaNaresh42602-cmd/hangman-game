import random

# List of predefined words
words = ["python", "apple", "banana", "computer", "school"]

# Select a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum incorrect guesses
attempts = 6

print("=== Welcome to Hangman Game ===")

while attempts > 0:
    display = ""

    # Display guessed letters and underscores
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    # Check if the player has guessed the word
    if "_" not in display:
        print("🎉 Congratulations! You guessed the word:", word)
        break

    # Take user input
    guess = input("Enter a letter: ").lower()

    # Check input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check correct or incorrect guess
    if guess in word:
        print("Correct!")
    else:
        attempts -= 1
        print("Wrong!")
        print("Attempts left:", attempts)

# If attempts become 0
if attempts == 0:
    print("\nGame Over!")
    print("The correct word was:", word)