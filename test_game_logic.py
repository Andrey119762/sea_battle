#!/usr/bin/env python3
"""
Простой тест для проверки логики игры
"""

import sys
import os
sys.path.insert(0, os.getcwd())

from src.engine.board import Board
from src.engine.ship import Ship

def test_basic_functionality():
    """Тест базовой функциональности"""
    print("Тест базовой функциональности...")
    
    # Создаем доску
    board = Board(10)
    print("Доска создана")
    
    # Проверяем методы
    print("Методы доступны:")
    print("- all_ships_destroyed:", hasattr(board, 'all_ships_destroyed'))
    print("- shoot:", hasattr(board, 'shoot'))
    print("- is_shot_at:", hasattr(board, 'is_shot_at'))
    
    # Создаем корабль и добавляем его на доску
    ship = Ship(3)  # Корабль длиной 3
    positions = [(0, 0), (0, 1), (0, 2)]
    
    success = board.place_ship(ship, positions)
    print("Размещение корабля:", success)
    
    # Проверяем выстрел
    hit, ship_hit = board.shoot(0, 0)
    print("Выстрел по кораблю:", hit)
    
    # Проверяем статус
    print("Все корабли уничтожены:", board.all_ships_destroyed())
    
    print("Тест завершен успешно!")

if __name__ == "__main__":
    test_basic_functionality()