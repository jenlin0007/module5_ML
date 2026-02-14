

class NumberStore:
    def __init__(self) -> None:
        self._data = []

    def insert(self, value: int) -> None:
        """Insert one integer into the store."""
        self._data.append(value)

    def find_index(self, x: int) -> int:
        """Return 1-based index of x if present; otherwise -1."""
        self._data.append(value)
