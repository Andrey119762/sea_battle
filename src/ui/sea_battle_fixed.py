from PyQt6.QtWidgets import (QMainWindow, QApplication, QGridLayout, QWidget, 
                             QVBoxLayout, QHBoxLayout, QLabel, QPushButton, 
                             QMessageBox, QComboBox, QGroupBox)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

from src.engine.board import Board
from src.ui.cell_button import CellButton

class SeaBattle(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Морской бой")
        self.setFixedSize(800, 600)
        
        # Game state variables
        self.player_board = Board()
        self.enemy_board = Board()
        self.current_orientation = "horizontal"  # or "vertical"
        self.selected_ship_size = 0
        self.ship_placement_phase = True  # True when placing ships, False during battle
        self.player_turn = True  # True when it's player's turn
        
        # Ship types: 4 single-deck, 3 two-deck, 2 three-deck, 1 four-deck
        self.ship_types = [4, 3, 2, 1]  # Number of ships for each size
        self.ship_sizes = [1, 2, 3, 4]  # Ship sizes
        self.placed_ships = {1: 0, 2: 0, 3: 0, 4: 0}  # Count of placed ships
        
        # UI elements
        self.status_label = QLabel("Расставьте корабли")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        
        self.orientation_combo = QComboBox()
        self.orientation_combo.addItems(["Горизонтально", "Вертикально"])
        self.orientation_combo.currentTextChanged.connect(self._on_orientation_changed)
        
        self.new_game_button = QPushButton("Новая игра")
        self.new_game_button = QPushButton("Новая игра")
        self.new_game_button.clicked.connect(self._new_game)
        
        # Add button for multiplayer mode
        self.multiplayer_button = QPushButton("Играть с другом")
        self.multiplayer_button.clicked.connect(self._start_multiplayer_mode)
        self.new_game_button.clicked.connect(self._new_game)
        
        # Create boards
        self.player_grid = QGridLayout()
        self.enemy_grid = QGridLayout()
        
        # Create buttons for player and enemy grids
        self.player_buttons = [[None for _ in range(10)] for _ in range(10)]
        self.enemy_buttons = [[None for _ in range(10)] for _ in range(10)]
        
        # Initialize the UI
        self._setup_ui()
        
        # Start a new game
        self._new_game()
    def _start_multiplayer_mode(self):
        """Start multiplayer mode"""
        # Reset game state for multiplayer
        self.multiplayer_mode = True
        self.player1_ships_placed = False
        self.player2_ships_placed = False
        self.current_player = 1
        
        # Reset boards
        self.player_board.reset()
        self.enemy_board.reset()
        
        # Reset game state
        self.ship_placement_phase = True
        self.player_turn = True
        self.placed_ships = {1: 0, 2: 0, 3: 0, 4: 0}
        self.selected_ship_size = 1
        
        # Reset UI
        self.status_label.setText("Игрок 1: Расставьте корабли")
        
        # Clear board buttons
        for row in range(10):
            for col in range(10):
                self.player_buttons[row][col].set_empty()
                self.enemy_buttons[row][col].set_empty()
                self.enemy_buttons[row][col].setEnabled(True)
                
        # Make enemy grid clickable again
        for row in range(10):
            for col in range(10):
                self.enemy_buttons[row][col].setEnabled(True)
        # Add ship selection buttons
        self._add_ship_selection()
        
        # Select the first ship type to place
        self.selected_ship_size = 1
        self.status_label.setText("Расставьте корабли")
        
        # Multiplayer mode variables
        self.multiplayer_mode = False
        self.player1_ships_placed = False
        self.player2_ships_placed = False
        self.current_player = 1  # 1 for player 1, 2 for player 2
        
        # Add ship selection buttons
        self._add_ship_selection()
        
        # Select the first ship type to place
        self.selected_ship_size = 1
        self.status_label.setText("Расставьте корабли: 1-палубный")
    
    def _add_ship_selection(self):
        """Add ship selection buttons for placing ships"""
        # Add ship selection buttons to the UI
        # This would normally be part of the status layout, but for now we'll add them as part of the interface
        pass
    
    def _select_ship(self, size: int):
        """Select a ship size to place"""
        if self.ship_placement_phase:
            self.selected_ship_size = size
            self.status_label.setText(f"Расставьте корабли: {size}-палубный")
    
    def _setup_ui(self):
        """Setup the user interface"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Status and controls
        status_layout = QHBoxLayout()
        status_layout.addWidget(self.status_label)
        status_layout.addWidget(self.orientation_combo)
        status_layout.addWidget(self.new_game_button)
        status_layout.addWidget(self.multiplayer_button)
        main_layout.addLayout(status_layout)
        main_layout = QVBoxLayout(central_widget)
        
        # Status and controls
        status_layout = QHBoxLayout()
        status_layout.addWidget(self.status_label)
        status_layout.addWidget(self.orientation_combo)
        status_layout.addWidget(self.new_game_button)
        main_layout.addLayout(status_layout)
        
        # Create board group boxes
        player_group = QGroupBox("Ваше поле")
        enemy_group = QGroupBox("Поле противника")
        
        player_layout = QVBoxLayout(player_group)
        enemy_layout = QVBoxLayout(enemy_group)
        
        # Add grids to groups
        player_layout.addLayout(self.player_grid)
        enemy_layout.addLayout(self.enemy_grid)
        
        # Add groups to main layout
        boards_layout = QHBoxLayout()
        boards_layout.addWidget(player_group)
        boards_layout.addWidget(enemy_group)
        main_layout.addLayout(boards_layout)
        
        # Initialize the grids with buttons
        self._init_grids()
    
    def _init_grids(self):
        """Initialize all grid buttons"""
        # Player grid (10x10)
        for row in range(10):
            for col in range(10):
                button = CellButton(row, col)
                button.cell_clicked.connect(self._on_player_cell_clicked)
                self.player_buttons[row][col] = button
                self.player_grid.addWidget(button, row, col)
                
                # Enemy grid (10x10) - clickable for shooting
                button = CellButton(row, col)
                button.cell_clicked.connect(self._on_enemy_cell_clicked)
                self.enemy_buttons[row][col] = button
                self.enemy_grid.addWidget(button, row, col)
    
    def _on_orientation_changed(self, text):
        """Handle orientation change"""
        self.current_orientation = "horizontal" if text == "Горизонтально" else "vertical"
    
    def _new_game(self):
        """Start a new game"""
        # Reset boards
        self.player_board.reset()
        self.enemy_board.reset()
        
        # Reset game state
        self.ship_placement_phase = True
        self.player_turn = True
        self.placed_ships = {1: 0, 2: 0, 3: 0, 4: 0}
        self.selected_ship_size = 1  # Start with 1-deck ship
        
        # Reset UI
        self.status_label.setText("Расставьте корабли: 1-палубный")
        
        # Clear board buttons
        for row in range(10):
            for col in range(10):
                self.player_buttons[row][col].set_empty()
                self.enemy_buttons[row][col].set_empty()
                self.enemy_buttons[row][col].setEnabled(True)
                
        # Make enemy grid clickable again
        for row in range(10):
            for col in range(10):
                self.enemy_buttons[row][col].setEnabled(True)

    def _on_player_cell_clicked(self, row: int, col: int):
        """Handle click on player's own board (for ship placement)"""
        if not self.ship_placement_phase:
    def _on_player_cell_clicked(self, row: int, col: int):
        """Handle click on player's own board (for ship placement)"""
        if not self.ship_placement_phase:
            return
            
        # If we're placing ships and have selected a ship size
        if self.selected_ship_size > 0:
            # Create positions for the ship based on orientation
            positions = []
            if self.current_orientation == "horizontal":
                # Check if ship fits horizontally
                if col + self.selected_ship_size <= 10:
                    for i in range(self.selected_ship_size):
                        positions.append((row, col + i))
            else:  # vertical
                # Check if ship fits vertically
                if row + self.selected_ship_size <= 10:
                    for i in range(self.selected_ship_size):
                        positions.append((row + i, col))
            
            # If we have valid positions, try to place the ship
            if positions:
                # Create a new ship with the given size
                from src.engine.ship import Ship
                ship = Ship(self.selected_ship_size)
                
                # Try to place the ship
                success = self.player_board.place_ship(ship, positions)
                if success:
                    # Update UI to show placed ship
                    for r, c in positions:
                        self.player_buttons[r][c].set_placed_ship()
                    
                    # Update placed ships count
                    self.placed_ships[self.selected_ship_size] += 1
                    
                    # Check if all ships of this size are placed
                    if self.placed_ships[self.selected_ship_size] >= self.ship_types[self.ship_sizes.index(self.selected_ship_size)]:
                        # Move to next ship size
                        for size in sorted(self.ship_sizes):
                            if self.placed_ships[size] < self.ship_types[self.ship_sizes.index(size)]:
                                self.selected_ship_size = size
                                if self.multiplayer_mode and not self.player1_ships_placed:
                                    self.status_label.setText("Игрок 1: Расставьте корабли")
                                else:
                                    self.status_label.setText("Игрок 2: Расставьте корабли")
                                return
                    else:
                        # Continue placing ships of the same size
                        pass
                    
                    # Check if all ships are placed
                    total_placed = sum(self.placed_ships.values())
                    total_required = sum(self.ship_types)
                    if total_placed >= total_required:
                        if not self.player1_ships_placed:
                            # Player 1 finished placing ships
                            self.player1_ships_placed = True
                            self.status_label.setText("Игрок 2: Расставьте корабли")
                            # Reset for player 2 placement
                            self.placed_ships = {1: 0, 2: 0, 3: 0, 4: 0}
                            self.selected_ship_size = 1
                        else:
                            # Both players finished placing ships - start battle
                            self.ship_placement_phase = False
                            self.status_label.setText("Битва начинается! Ход Игрока 1")
                            
                            # Hide player's own ships from enemy view
                            for row in range(10):
                                for col in range(10):
                                    if self.player_board.is_position_occupied(row, col):
                                        self.player_buttons[row][col].set_placed_ship()
                                    else:
                                        self.player_buttons[row][col].set_empty()
                            
                            # Disable player grid and enable enemy grid for shooting
                            for row in range(10):
                                for col in range(10):
                                    self.player_buttons[row][col].setEnabled(False)
                    else:
                        # Continue placing ships of the same size or next size
                        pass
            return
            
        # If we're placing ships and have selected a ship size
        if self.selected_ship_size > 0:
            # Create positions for the ship based on orientation
            positions = []
            if self.current_orientation == "horizontal":
                # Check if ship fits horizontally
                if col + self.selected_ship_size <= 10:
                    for i in range(self.selected_ship_size):
                        positions.append((row, col + i))
            else:  # vertical
                # Check if ship fits vertically
                if row + self.selected_ship_size <= 10:
                    for i in range(self.selected_ship_size):
                        positions.append((row + i, col))
            
            # If we have valid positions, try to place the ship
            if positions:
                # Create a new ship with the given size
                from src.engine.ship import Ship
                ship = Ship(self.selected_ship_size)
                
                # Try to place the ship
                success = self.player_board.place_ship(ship, positions)
                if success:
                    # Update UI to show placed ship
                    for r, c in positions:
                        self.player_buttons[r][c].set_placed_ship()
                    
                    # Update placed ships count
                    self.placed_ships[self.selected_ship_size] += 1
                    
                    # Check if all ships of this size are placed
                    if self.placed_ships[self.selected_ship_size] >= self.ship_types[self.ship_sizes.index(self.selected_ship_size)]:
                        # Move to next ship size
                        for size in sorted(self.ship_sizes):
                            if self.placed_ships[size] < self.ship_types[self.ship_sizes.index(size)]:
                                self.selected_ship_size = size
                                self.status_label.setText(f"Расставьте корабли: {size}-палубный")
                                return
                    
                    # Check if all ships are placed
                    total_placed = sum(self.placed_ships.values())
                    total_required = sum(self.ship_types)
                    if total_placed >= total_required:
                        self.ship_placement_phase = False
                        self.status_label.setText("Битва начинается!")
                        # Place enemy ships randomly
                        self.enemy_board.place_ships_randomly()
                        # Disable player grid and enable enemy grid for shooting
                        for row in range(10):
                            for col in range(10):
                                self.player_buttons[row][col].setEnabled(False)
                    else:
                        # Continue placing ships of the same size or next size
                        pass

    def _on_enemy_cell_clicked(self, row: int, col: int):
        """Handle click on enemy's board (for shooting)"""
        if self.ship_placement_phase or not self.player_turn:
            return
            
        # Check if this cell was already shot at
        if self.enemy_board.is_shot_at(row, col):
            return
            
        # Process the shot
        hit, ship = self.enemy_board.shoot(row, col)
        
        # Update UI based on result
        button = self.enemy_buttons[row][col]
        if hit:
            button.set_hit()
        else:
            button.set_miss()
            
        # Check if game is over (all enemy ships destroyed)
        if self.enemy_board.all_ships_destroyed():
            self.status_label.setText("Победа! Все корабли противника уничтожены!")
            for row in range(10):
                for col in range(10):
                    self.enemy_buttons[row][col].setEnabled(False)
            return
            
        # Switch to enemy turn (simple AI)
        self.player_turn = False
        # Add a small delay before enemy's turn to make it more visible
        from PyQt6.QtCore import QTimer
        QTimer.singleShot(500, self._enemy_turn)  # 0.5 second delay

    def _enemy_turn(self):
        """Handle enemy's turn (simple AI)"""
        # Simple AI: shoot at random unshot cell
        import random
        
        # Find all unshot cells
        unshot_cells = []
        for row in range(10):
            for col in range(10):
                if not self.player_board.is_shot_at(row, col):
                    unshot_cells.append((row, col))
                    
        if unshot_cells:
            # Choose random cell
            row, col = random.choice(unshot_cells)
            
            # Process the shot
            hit, ship = self.player_board.shoot(row, col)
            
            # Update UI based on result
            button = self.player_buttons[row][col]
            if hit:
                button.set_hit()
            else:
                button.set_miss()
                
            # Check if player's ships are all destroyed
            if self.player_board.all_ships_destroyed():
                self.status_label.setText("Поражение! Все ваши корабли уничтожены!")
                for row in range(10):
                    for col in range(10):
                        self.player_buttons[row][col].setEnabled(False)
                return
                
            # Switch back to player's turn
            self.player_turn = True
        else:
            # No more cells to shoot at - this shouldn't happen in normal gameplay
            self.player_turn = True
