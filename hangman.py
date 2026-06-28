import random

# List of words
words = ["apple", "python", "house", "chair", "water"]

# Randomly select a word
word = random.choice(words)

# Create blanks
guessed_word = ["_"] * len(word)

# Number of wrong attempts
attempts = 6

# Store guessed letters
guessed_letters = []

print("🎮 Welcome to Hangman Game!")

while attempts > 0 and "_" in guessed_word:
    print("\nWord:", " ".join(guessed_word))
    print("Attempts left:", attempts)

    # Take input from user
    guess = input("Enter a letter: ").lower()

    # Check if input is valid
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter only one letter.")
        continue

    # Check if letter was already guessed
    if guess in guessed_letters:
        print("⚠️ You already guessed this letter.")
        continue

    guessed_letters.append(guess)

    # Check if guessed letter is in the word
    if guess in word:
        print("✅ Correct Guess!")

        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        print("❌ Wrong Guess!")
        attempts -= 1

# Final result
if "_" not in guessed_word:
    print("\n🎉 Congratulations! You guessed the word:", word)
else:
    print("\n💀 Game Over!")
    print("The correct word was:", word)