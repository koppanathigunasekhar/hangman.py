import random

words = ["python", "computer", "college", "coding", "student"]

word = random.choice(words)
guessed = []
attempts = 6

print("Welcome to Hangman Game!")

while attempts > 0:
    display = " ".join(
        letter if letter in guessed else "_"
        for letter in word
    )

    print("\nWord:", display)
    print("Remaining attempts:", attempts)

    if "_" not in display:
        print("Congratulations! You won!")
        break

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter a valid letter.")
        continue

    if guess in guessed:
        print("Already guessed!")
        continue

    guessed.append(guess)

    if guess in word:
        print("Correct guess!")
    else:
        attempts -= 1
        print("Wrong guess!")

else:
    print("Game Over! The word was:", word)