import random

words = ["python", "hangman", "developer", "internship", "keyboard"]
max_wrong = 6

def play():
    word = random.choice(words)
    guessed = set()
    wrong = 0

    print("Welcome to Hangman!")
    print(f"The word has {len(word)} letters. You have {max_wrong} wrong guesses allowed.\n")

    while wrong < max_wrong:
        display = ""
        for letter in word:
            if letter in guessed:
                display += letter + " "
            else:
                display += "_ "

        print(display)
        print(f"Wrong guesses left: {max_wrong - wrong}")

        if "_" not in display:
            print("\nYou guessed it! The word was:", word)
            return

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.\n")
            continue

        if guess in guessed:
            print("You already tried that letter.\n")
            continue

        guessed.add(guess)

        if guess in word:
            print("Correct!\n")
        else:
            wrong += 1
            print(f"Wrong! ({wrong}/{max_wrong})\n")

    print("You lost! The word was:", word)


if __name__ == "__main__":
    while True:
        play()
        again = input("\nPlay again? (y/n): ").lower()
        if again != "y":
            print("Thanks for playing!")
            break
