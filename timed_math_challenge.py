import operator
import random
import time

OPERATORS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
}
MIN_OPERAND = 2
MAX_OPERAND = 15
TOTAL_PROBLEMS = [5, 10, 15, 20, 25]


def get_problem_count(options=None):
    """Prompt the user to choose a valid number of problems from options."""
    if options is None:
        options = TOTAL_PROBLEMS
    while True:
        raw = input(f"Choose how many problems you want to solve {options}: ").strip()
        try:
            count = int(raw)
        except ValueError:
            print("Please enter a valid number from the list!")
            continue

        if count in options:
            return count
        print("Please choose a valid number from the list!")


def generate_problem():
    """Generate a random arithmetic expression and its integer answer."""
    left = random.randint(MIN_OPERAND, MAX_OPERAND)
    right = random.randint(MIN_OPERAND, MAX_OPERAND)
    op_symbol = random.choice(list(OPERATORS.keys()))

    exp = f"{left} {op_symbol} {right}"
    answer = OPERATORS[op_symbol](left, right)
    return exp, answer


def main():
    try:
        problem_count = get_problem_count()
    except (KeyboardInterrupt, EOFError):
        print("\nChallenge cancelled.")
        return

    wrong = 0
    total_attempts = 0

    try:
        input("PRESS ENTER TO START !!")
    except (KeyboardInterrupt, EOFError):
        print("\nChallenge cancelled.")
        return

    print("-------------------------")
    start_time = time.perf_counter()

    for i in range(problem_count):
        exp, answer = generate_problem()
        while True:
            try:
                guess_raw = input(f"Problem #{i + 1}: {exp} = ").strip()
            except (KeyboardInterrupt, EOFError):
                print("\nChallenge ended early.")
                return

            if guess_raw.lower() in ("q", "quit", "exit"):
                print("Challenge ended early.")
                return

            try:
                guess = int(guess_raw)
            except ValueError:
                print("Please enter a valid integer (or 'q' to quit).")
                continue

            total_attempts += 1
            if guess == answer:
                break

            wrong += 1
            print("Incorrect, try again!")

    total_time = time.perf_counter() - start_time
    accuracy = (problem_count / total_attempts * 100) if total_attempts else 0.0
    print("-------------------------")
    print(
        f"NICE WORK! You finished {problem_count} problems in {total_time:.2f} seconds "
        f"with {wrong} wrong attempt(s) ({accuracy:.1f}% accuracy)."
    )


if __name__ == "__main__":
    main()
