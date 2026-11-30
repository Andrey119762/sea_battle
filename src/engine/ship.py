from typing import List, Tuple

class Ship:
    def __init__(self, size: int):
        self.size = size
        self.positions: List[Tuple[int, int]] = []  # List of (row, col) tuples
        self.hits: List[bool] = [False] * size  # Track hits on each segment
        self.is_sunk = False

    def add_position(self, row: int, col: int):
        self.positions.append((row, col))

    def hit(self, index: int) -> bool:
        """Hit a ship segment and return True if it's sunk"""
        if 0 <= index < len(self.hits):
            self.hits[index] = True
            self.is_sunk = all(self.hits)
            return self.is_sunk
        return False

    def get_size(self) -> int:
        return self.size

    def get_positions(self) -> List[Tuple[int, int]]:
        return self.positions.copy()

    def is_hit(self, index: int) -> bool:
        if 0 <= index < len(self.hits):
            return self.hits[index]
        return False