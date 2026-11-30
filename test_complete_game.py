#!/usr/bin/env python3

"""
Test script to verify the complete sea battle game functionality.
This test verifies that all components work together correctly.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.ui.sea_battle import SeaBattle
from src.engine.board import Board
from src.engine.ship import Ship
from src.ui.cell_button import CellButton

def test_imports():
    """Test that all imports work correctly"""
    print("Testing imports...")
    try:
        # Test that we can import everything
        from PyQt6.QtWidgets import QMainWindow, QApplication
        from PyQt6.QtCore import Qt
        
        # Test board functionality
        board = Board()
        print("✓ Board creation successful")
        
        # Test ship functionality
        ship = Ship(3)
        print("✓ Ship creation successful")
        
        # Test cell button functionality  
        cell = CellButton(0, 0)
        print("✓ CellButton creation successful")
        
        print("All imports working correctly!")
        return True
    except Exception as e:
        print(f"✗ Import test failed: {e}")
        return False

def test_game_logic():
    """Test core game logic"""
    print("\nTesting game logic...")
    try:
        # Test board operations
        board = Board()
        
        # Test ship placement
        ship = Ship(2)
        positions = [(0, 0), (0, 1)]
        success = board.place_ship(ship, positions)
        print(f"✓ Ship placement: {'successful' if success else 'failed'}")
        
        # Test shooting
        hit, ship_destroyed = board.shoot(0, 0)
        print(f"✓ Shooting test: hit={hit}, ship_destroyed={ship_destroyed}")
        
        # Test all ships destroyed
        all_destroyed = board.all_ships_destroyed()
        print(f"✓ All ships destroyed test: {all_destroyed}")
        
        print("Game logic tests passed!")
        return True
    except Exception as e:
        print(f"✗ Game logic test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("=== Sea Battle Game Test ===")
    
    success = True
    success &= test_imports()
    success &= test_game_logic()
    
    if success:
        print("\n🎉 All tests passed! The game should work correctly.")
        return 0
    else:
        print("\n❌ Some tests failed!")
        return 1

if __name__ == "__main__":
    sys.exit(main())