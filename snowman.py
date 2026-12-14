import random

WORDS = ["python", "git", "github", "snowman", "meltdown"]

STAGES = [
    """
      ___
     /___\\
     (o o)
     ( : )
     ( : )
    """,
    """
      ___
     /___\\
     (o o)
     ( : )
    """,
    """
      ___
     /___\\
     (o o)
    """,
    """
      ___
     /___\\
    """
]


def get_random_word():
    return WORDS[random.randint(0, len(WORDS) - 1)]


def display_game_state(mistakes, secret_word, guessed_letters):
    print(STAGES[mistakes])

    for letter in secret_word:
        if letter in guessed_letters:
            print(letter, end=" ")
        else:
            print("_", end=" ")

    print()


def play_game():
    secret_word = get_random_word()
    mistakes = 0
    guessed_letters = []

    print("Welcome to Snowman Meltdown!")

    display_game_state(mistakes, secret_word, guessed_letters)

    guess = input("Guess a letter: ").lower()
    print("You guessed:", guess)


if __name__ == "__main__":
    play_game()