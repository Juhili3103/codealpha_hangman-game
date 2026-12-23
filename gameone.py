import random

def play_hangman():
    words = ["python", "coding", "laptop", "guitar", "rocket"]
    secret_word = random.choice(words)
    guessed_letters = []
    incorrect_guesses = 0
    max_attempts = 6

    print("Welcome to Hangman! Guess the word one letter at a time.")

    while incorrect_guesses < max_attempts:
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print(f"\nWord: {display_word.strip()}")
        print(f"Remaining wrong guesses: {max_attempts - incorrect_guesses}")

        if "_" not in display_word:
            print(f"Congratulations! You guessed the word: '{secret_word}'")
            return

        guess = input("Enter a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.")

    print(f"\nGame Over! The word was: '{secret_word}'")

if __name__ == "__main__":
    play_hangman()