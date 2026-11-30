from PyQt6.QtWidgets import QPushButton
from PyQt6.QtCore import pyqtSignal
from PyQt6.QtGui import QColor

class CellButton(QPushButton):
    # Signal for when a cell is clicked
    cell_clicked = pyqtSignal(int, int)  # row, col
    
    def __init__(self, row: int, col: int, parent=None):
        super().__init__(parent)
        self.row = row
        self.col = col
        self.setStyleSheet("""
            QPushButton {
                background-color: #87CEEB;
                border: 1px solid #696969;
                min-width: 38px;
                min-height: 38px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #ADD8E6;
            }
        """)
        self.clicked.connect(self._on_click)
        
    def _on_click(self):
        """Handle button click"""
        self.cell_clicked.emit(self.row, self.col)
        
    def set_hit(self):
        """Mark cell as hit (red with X)"""
        self.setStyleSheet("""
            QPushButton {
                background-color: red;
                border: 1px solid #696969;
                min-width: 38px;
                min-height: 38px;
                font-size: 16px;
                font-weight: bold;
                color: white;
            }
        """)
        self.setText("✕")
        
    def set_miss(self):
        """Mark cell as miss (light gray with dot)"""
        self.setStyleSheet("""
            QPushButton {
                background-color: lightgray;
                border: 1px solid #696969;
                min-width: 38px;
                min-height: 38px;
                font-size: 16px;
                font-weight: bold;
                color: black;
            }
        """)
        self.setText("•")
        
    def set_ship(self):
        """Mark cell as containing a ship (blue)"""
        self.setStyleSheet("""
            QPushButton {
                background-color: #87CEEB;
                border: 1px solid #696969;
                min-width: 38px;
                min-height: 38px;
                font-size: 16px;
                font-weight: bold;
            }
        """)
        
    def set_empty(self):
        """Mark cell as empty (light blue)"""
        self.setStyleSheet("""
            QPushButton {
                background-color: #87CEEB;
                border: 1px solid #696969;
                min-width: 38px;
                min-height: 38px;
                font-size: 16px;
                font-weight: bold;
            }
        """)
        
    def set_placed_ship(self):
        """Mark cell as placed ship (dark blue)"""
        self.setStyleSheet("""
            QPushButton {
                background-color: #4682B4;
                border: 1px solid #696969;
                min-width: 38px;
                min-height: 38px;
                font-size: 16px;
                font-weight: bold;
                color: white;
            }
        """)
        
    def set_destroyed(self):
        """Mark cell as destroyed ship (black with boom)"""
        self.setStyleSheet("""
            QPushButton {
                background-color: black;
                border: 1px solid #696969;
                min-width: 38px;
                min-height: 38px;
                font-size: 16px;
                font-weight: bold;
                color: white;
            }
        """)
        self.setText("BOOM")