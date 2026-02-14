

from module5_mod import NumberStore


def _read_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid integer.")


def _read_positive_int(prompt: str) -> int:
    while True:
        n = _read_int(prompt)
        if n > 0:
            return n
        print("Please enter a positive integer (> 0).")


def main() -> None:
    store = NumberStore()

    n = _read_positive_int("Enter N (positive integer): ")

    for i in range(1, n + 1):
        val = _read_int(f"Enter number {i}/{n}: ")
        store.insert(val)

    x = _read_int("Enter X (integer): ")
    print(store.find_index(x))


if __name__ == "__main__":
    main()
