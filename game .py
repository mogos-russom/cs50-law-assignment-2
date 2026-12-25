import random

MAX_GUESSES = 5


def main():
    target = random.randint(1, 25)
    guesses_used = 0

    while guesses_used < MAX_GUESSES:
        raw = input("Guess (1-25): ").strip()
        try:
            guess = int(raw)
        except ValueError:
            print("Enter a whole number.")
            continue

        if guess < 1 or guess > 25:
            print("Enter a number from 1 to 25.")
            continue

        guesses_used += 1
        if guess < target:
            print("Too small!")
        elif guess > target:
            print("Too large!")
        else:
            print("Just right!")
            return

    print(f"Out of guesses! The number was {target}.")


if __name__ == "__main__":
    main()
