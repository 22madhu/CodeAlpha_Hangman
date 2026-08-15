import random

# 5 predefined words
words = ["python", "computer", "programming", "keyboard", "internet"]

# Select a random word
word = random.choice(words)

# Number of allowed wrong guesses
max_attempts = 6
wrong_attempts = 0

# Store guessed letters
guessed_letters = []

# Display hidden word
display_word = ["_"] * len(word)

print("================================")
print("       HANGMAN GAME")
print("================================")
print("Guess the word one letter at a time.")
print("You have", max_attempts, "wrong attempts.")

while wrong_attempts < max_attempts and "_" in display_word:

    print("\nWord:", " ".join(display_word))

    if guessed_letters:
        print("Guessed letters:", ", ".join(guessed_letters))

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")

        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess

    else:
        wrong_attempts += 1
        print("Wrong guess!")
        print("Attempts remaining:", max_attempts - wrong_attempts)

if "_" not in display_word:
    print("\nCongratulations!")
    print("You guessed the word:", word)
else:
    print("\nGame Over!")
    print("The correct word was:", word)