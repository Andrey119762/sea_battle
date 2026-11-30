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
        self.new_game_button.clicked.connect(self._new_game)

        # Create boards
        self.player_grid = QGridLayout()
        self.enemy_grid = QGridLayout()

        # Create buttons for player and enemy grids
        self.player_buttons = [[None for _ in range(10)] for _ in range(10)]
        self.enemy_buttons = [[None for _ in range(10)] for _ in range(10)]

        # Initialize the UI
        self._setup_ui()

    def _setup_ui(self):
        """Setup the user interface"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Create main layout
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