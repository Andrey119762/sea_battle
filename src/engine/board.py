from typing import List, Tuple, Optional
from .ship import Ship

class Board:
    def __init__(self, size: int = 10):
        self.size = size
        self.grid = [[None for _ in range(size)] for _ in range(size)]  # Grid of ships or None
        self.ships: List[Ship] = []
        self.ship_positions: set = set()  # Positions occupied by ships
        self.shots: set = set()  # Positions that have been shot at

    def is_valid_position(self, row: int, col: int) -> bool:
        """Check if position is within board boundaries"""
        return 0 <= row < self.size and 0 <= col < self.size

    def is_position_occupied(self, row: int, col: int) -> bool:
        """Check if position is occupied by a ship"""
        return (row, col) in self.ship_positions

    def get_ship_at_position(self, row: int, col: int) -> Optional[Ship]:
        """Get the ship at given position"""
        if not self.is_valid_position(row, col):
            return None
        return self.grid[row][col]

    def is_valid_ship_placement(self, positions: List[Tuple[int, int]]) -> bool:
        """Check if ship can be placed at given positions (no overlapping, no adjacent ships)"""
        # Check if all positions are valid and not occupied
        for row, col in positions:
            if not self.is_valid_position(row, col):
                return False
            if self.is_position_occupied(row, col):
                return False

        # Check if any adjacent cells (including diagonals) have ships
        for row, col in positions:
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    if dr == 0 and dc == 0:
                        continue  # Skip the ship's own position
                    adj_row, adj_col = row + dr, col + dc
                    if self.is_valid_position(adj_row, adj_col) and self.is_position_occupied(adj_row, adj_col):
                        return False

        return True

    def place_ship(self, ship: Ship, positions: List[Tuple[int, int]]) -> bool:
        """Place a ship on the board if valid"""
        if not self.is_valid_ship_placement(positions):
            return False

        # Place ship
        for row, col in positions:
            self.grid[row][col] = ship
            self.ship_positions.add((row, col))
        ship.positions = positions
        self.ships.append(ship)
        return True

    def shoot(self, row: int, col: int) -> Tuple[bool, Optional[Ship]]:
        """Shoot at position. Return (hit, ship) where hit is True if ship was hit and ship is the ship that was hit or None"""
        if not self.is_valid_position(row, col):
            return False, None

        # Mark as shot
        self.shots.add((row, col))
        
        # Check if there's a ship at this position
        ship = self.grid[row][col]
        if ship is not None:
            # Find which segment was hit
            for i, (ship_row, ship_col) in enumerate(ship.positions):
                if ship_row == row and ship_col == col:
                    ship.hit(i)
                    return True, ship
        
        return False, None

    def get_ships(self) -> List[Ship]:
        return self.ships.copy()

    def are_all_ships_sunk(self) -> bool:
        """Check if all ships are sunk"""
        for ship in self.ships:
            if not ship.is_sunk:
                return False
        return True

    def all_ships_destroyed(self) -> bool:
        """Check if all ships are destroyed (alias for are_all_ships_sunk)"""
        return self.are_all_ships_sunk()

    def is_shot_at(self, row: int, col: int) -> bool:
        """Check if position was already shot at"""
        return (row, col) in self.shots

    def reset(self):
        """Reset the board"""
        self.grid = [[None for _ in range(self.size)] for _ in range(self.size)]
        self.ships.clear()
        self.ship_positions.clear()
        self.shots.clear()
        
    def place_ships_randomly(self):
        """Place all ships randomly on the board"""
        from src.engine.ship import Ship
        import random
        
        # Define ship sizes and counts
        ship_types = [4, 3, 2, 1]  # Number of ships for each size
        ship_sizes = [1, 2, 3, 4]  # Ship sizes
        
        # Place each type of ship
        for size in ship_sizes:
            count = ship_types[ship_sizes.index(size)]
            for _ in range(count):
                placed = False
                max_attempts = 100  # Prevent infinite loop
                attempts = 0
                
                while not placed and attempts < max_attempts:
                    # Random orientation
                    orientation = random.choice(["horizontal", "vertical"])
                    
                    # Random position
                    if orientation == "horizontal":
                        row = random.randint(0, self.size - 1)
                        col = random.randint(0, self.size - size)
                    else:  # vertical
                        row = random.randint(0, self.size - size)
                        col = random.randint(0, self.size - 1)
                    
                    # Get positions for this ship
                    positions = []
                    if orientation == "horizontal":
                        for i in range(size):
                            positions.append((row, col + i))
                    else:  # vertical
                        for i in range(size):
                            positions.append((row + i, col))
                    
                    # Try to place the ship
                    ship = Ship(size)
                    placed = self.place_ship(ship, positions)
                    attempts += 1