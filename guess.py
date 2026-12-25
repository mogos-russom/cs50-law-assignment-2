import random


def main():
    secret = random.randint(1, 10)
    tries = 0

    while True:
        raw = input("Guess (1-10): ").strip()
        try:
            guess = int(raw)
        except ValueError:
            print("Enter a whole number.")
            continue

        if guess < 1 or guess > 10:
            print("Enter a number from 1 to 10.")
            continue

        tries += 1
        if guess < secret:
            print("Too low.")
        elif guess > secret:
            print("Too high.")
        else:
            print(f"Got it in {tries} tries.")
            break


if __name__ == "__main__":
    main()
