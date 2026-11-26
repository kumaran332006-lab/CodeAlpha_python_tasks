import random

HANGMAN_STAGES = [
    """
      +---+
      |   |
          |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    """,
]

# 5 predefined words with helpful clues for the optional hint feature
WORD_BANK = {
    "python": "A popular high-level programming language known for readability.",
    "algorithm": "A step-by-step procedure for solving a problem or computation.",
    "variable": "A named storage location in memory that holds a value.",
    "function": "A reusable block of code designed to perform a specific task.",
    "database": "An organized collection of structured data stored electronically.",
}


def render_word(secret_word: str, guessed_letters: set[str]) -> str:
    return " ".join(
        letter if letter in guessed_letters else "_" for letter in secret_word
    )


def play_round(max_attempts: int = 6) -> bool:
    secret_word, clue = random.choice(list(WORD_BANK.items()))
    guessed_letters: set[str] = set()
    wrong_guesses = 0
    hint_used = False

    print("\n--- New Round Started! ---")
    print("Tip: Enter a single letter, type 'hint' (once per round), or guess the full word.")

    while wrong_guesses < max_attempts:
        stage_index = min(
            int((wrong_guesses / max_attempts) * (len(HANGMAN_STAGES) - 1)),
            len(HANGMAN_STAGES) - 1,
        )
        print(HANGMAN_STAGES[stage_index])
        print(f"Word:              {render_word(secret_word, guessed_letters)}")
        print(f"Wrong guesses:     {wrong_guesses}/{max_attempts}")
        print(
            f"Guessed letters:   {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}"
        )

        if all(ch in guessed_letters for ch in secret_word):
            print(f"\nYou solved it! The word was '{secret_word}'.")
            return True

        choice = input("\nYour guess (letter / word / 'hint'): ").strip().lower()

        if not choice:
            print("Please enter a guess or type 'hint'.")
            continue

        # Optional hint feature
        if choice == "hint":
            if hint_used:
                print("You have already used your hint for this round.")
                continue
            unrevealed = [ch for ch in secret_word if ch not in guessed_letters]
            if unrevealed:
                revealed_char = random.choice(unrevealed)
                guessed_letters.add(revealed_char)
                hint_used = True
                print(f"Clue: {clue}")
                print(f"Hint revealed letter: '{revealed_char}'")
            continue

        # Full-word guess option
        if len(choice) > 1:
            if not choice.isalpha():
                print("Please enter only alphabetic characters.")
                continue
            if choice == secret_word:
                print(f"\nDirect hit! You guessed '{secret_word}'!")
                return True
            wrong_guesses += 1
            print(f"'{choice}' is not the secret word.")
            continue

        # Single-letter guess validation
        if not choice.isalpha():
            print("Invalid input. Enter a single letter from A-Z.")
            continue

        if choice in guessed_letters:
            print(f"You already guessed '{choice}'. Try another letter.")
            continue

        guessed_letters.add(choice)

        if choice in secret_word:
            print(f"Nice! '{choice}' is in the word.")
        else:
            wrong_guesses += 1
            print(f"Nope! '{choice}' is not in the word.")

    print(HANGMAN_STAGES[-1])
    print(f"Out of guesses! The secret word was '{secret_word}'.")
    return False


def choose_difficulty() -> int:
    print("=== CodeAlpha Hangman (Advanced Console Edition) ===")
    print("Select difficulty:")
    print("1. Easy   (8 wrong guesses allowed)")
    print("2. Normal (6 wrong guesses allowed - Standard)")
    print("3. Hard   (4 wrong guesses allowed)")

    while True:
        selection = input("Enter 1, 2, or 3 (default 2): ").strip()
        if selection in ("", "2"):
            return 6
        if selection == "1":
            return 8
        if selection == "3":
            return 4
        print("Invalid choice. Please enter 1, 2, or 3.")


def main() -> None:
    max_attempts = choose_difficulty()
    wins = 0
    losses = 0
    streak = 0

    while True:
        won = play_round(max_attempts=max_attempts)
        if won:
            wins += 1
            streak += 1
        else:
            losses += 1
            streak = 0

        print(f"\nScoreboard -> Wins: {wins} | Losses: {losses} | Current Streak: {streak}")

        replay = input("Play another round? (y/n): ").strip().lower()
        if replay != "y":
            print("\nThanks for playing! Final Scoreboard:")
            print(f"Wins: {wins} | Losses: {losses} | Best/Final Streak: {streak}")
            break


if __name__ == "__main__":
    main()