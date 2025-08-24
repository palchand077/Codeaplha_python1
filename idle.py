import random

def hangman():
    # Predefined list of words
    words = ["python", "code", "alpha", "hangman", "program"]
    word = random.choice(words)  # Randomly select a word
    guessed_word = ["_"] * len(word)  # Display underscores for each letter
    attempts = 6
    guessed_letters = []

    print("🎮 Welcome to Hangman Game! 🎮")
    print("You have", attempts, "attempts to guess the word.")
    print(" ".join(guessed_word))

    while attempts > 0 and "_" in guessed_word:
        guess = input("\nGuess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("⚠ Please enter a single alphabet only.")
            continue

        if guess in guessed_letters:
            print("⚠ You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("✅ Correct guess!")
            for i, letter in enumerate(word):
                if letter == guess:
                    guessed_word[i] = guess
        else:
            attempts -= 1
            print("❌ Wrong guess! Attempts left:", attempts)

        print(" ".join(guessed_word))

    if "_" not in guessed_word:
        print("\n🎉 Congratulations! You guessed the word:", word)
    else:
        print("\n💀 Game Over! The word was:", word)

# Run the game
hangman()
