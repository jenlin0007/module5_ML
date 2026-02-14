
class NumberStore:
    def __init__(self) -> None:
        self._data = []

    def insert(self, value: int) -> None:
        """Insert one integer into the store."""
        self._data.append(value)

    def find_index(self, x: int) -> int:
        """Return 1-based index of x if present; otherwise -1."""
        for i, v in enumerate(self._data, start=1):
            if v == x:
                return i
        return -1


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
