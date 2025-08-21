import random

# Step 1: Predefined words
words = ["python", "hangman", "code", "alpha", "game"]

# Step 2: Randomly choose a word
word = random.choice(words)
guessed = ["_"] * len(word)
attempts = 6
used_letters = []

print("Welcome to Hangman! Guess the word.")

# Step 3: Main game loop
while attempts > 0 and "_" in guessed:
    print("\nWord: ", " ".join(guessed))
    print("Attempts left:", attempts)
    print("Used letters:", used_letters)

    guess = input("Enter a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("❌ Enter only one alphabet.")
        continue

    if guess in used_letters:
        print("⚠️ You already guessed that letter.")
        continue

    used_letters.append(guess)

    if guess in word:
        print("✅ Good guess!")
        for i, letter in enumerate(word):
            if letter == guess:
                guessed[i] = guess
    else:
        print("❌ Wrong guess!")
        attempts -= 1

# Step 4: Game result
if "_" not in guessed:
    print("\n🎉 You won! The word was:", word)
else:
    print("\n💀 You lost! The word was:", word)
