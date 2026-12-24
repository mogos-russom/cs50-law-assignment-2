import random


def get_level():
    while True:
        try:
            level = int(input("Level (positive integer): ").strip())
            if level > 0:
                return level
        except ValueError:
            pass
        print("Enter a positive integer.")


def main():
    level = get_level()
    target = random.randint(1, level)

    while True:
        try:
            guess = int(input("Guess: ").strip())
        except ValueError:
            continue

        if guess < 1:
            continue
        if guess < target:
            print("Too small!")
        elif guess > target:
            print("Too large!")
        else:
            print("Just right!")
            break


if __name__ == "__main__":
    main()
