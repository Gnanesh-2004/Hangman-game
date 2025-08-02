import random

# Step 1: Predefined words
word_list = ["apple", "robot", "magic", "train", "light"]
word_to_guess = random.choice(word_list)

# Step 2: Game state
guessed = ["_"] * len(word_to_guess)
attempts_remaining = 6
guessed_letters = []

# Step 3: Game loop
print("🎯 Welcome to Hangman!")
print("Try to guess the word, one letter at a time.")

while attempts_remaining > 0 and "_" in guessed:
    print("\nWord:", " ".join(guessed))
    print("Incorrect guesses left:", attempts_remaining)
    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You've already tried that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word_to_guess:
        print("✅ Correct!")
        for i in range(len(word_to_guess)):
            if word_to_guess[i] == guess:
                guessed[i] = guess
    else:
        print("❌ Wrong guess.")
        attempts_remaining -= 1

# Step 4: Game result
if "_" not in guessed:
    print("\n🎉 You win! The word was:", word_to_guess)
else:
    print("\n💀 Game over. The word was:", word_to_guess)