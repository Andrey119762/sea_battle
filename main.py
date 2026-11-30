#!/usr/bin/env python3

import sys
from PyQt6.QtWidgets import QApplication
from src.ui.sea_battle import SeaBattle

def main():
    app = QApplication(sys.argv)
    game = SeaBattle()
    game.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
