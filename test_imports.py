#!/usr/bin/env python3

import sys
import os

# Add current directory to path
sys.path.insert(0, os.getcwd())

try:
    # Test imports
    from src.engine.board import Board
    from src.engine.ship import Ship
    from src.ui.cell_button import CellButton
    from src.ui.sea_battle import SeaBattle
    
    print("All imports successful!")
    
    # Test basic functionality
    board = Board(10)
    ship = Ship(3)
    print("Basic functionality test completed successfully!")
    
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)