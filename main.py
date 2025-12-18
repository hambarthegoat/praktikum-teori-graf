import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QPushButton, QLabel)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QPalette, QColor

from knights_tour import KnightsTourWindow
from lis_problem import LISWindow


class MainMenu(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Praktikum Teori Graf")
        self.setGeometry(100, 100, 600, 400)
        self.setup_ui()
        
    def setup_ui(self):
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(50, 50, 50, 50)
        
        # Title
        title = QLabel("PRAKTIKUM TEORI GRAF")
        title.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: #2c3e50; margin-bottom: 20px;")
        
        # Subtitle
        subtitle = QLabel("Pilih Permasalahan yang Ingin Diselesaikan")
        subtitle.setFont(QFont("Arial", 12))
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: #7f8c8d; margin-bottom: 10px;")
        
        # Button 1 - Knight's Tour
        btn1 = QPushButton("The Knight's Tour Problem")
        btn1.setFont(QFont("Arial", 14))
        btn1.setMinimumHeight(80)
        btn1.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                border-radius: 10px;
                padding: 20px;
                border: none;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QPushButton:pressed {
                background-color: #21618c;
            }
        """)
        btn1.clicked.connect(self.open_knights_tour)
        
        # Button 2 - LIS
        btn2 = QPushButton("Largest Monotonically Increasing Subsequence")
        btn2.setFont(QFont("Arial", 14))
        btn2.setMinimumHeight(80)
        btn2.setStyleSheet("""
            QPushButton {
                background-color: #2ecc71;
                color: white;
                border-radius: 10px;
                padding: 20px;
                border: none;
            }
            QPushButton:hover {
                background-color: #27ae60;
            }
            QPushButton:pressed {
                background-color: #1e8449;
            }
        """)
        btn2.clicked.connect(self.open_lis)
        
        # Exit button
        btn_exit = QPushButton("Keluar")
        btn_exit.setFont(QFont("Arial", 11))
        btn_exit.setMinimumHeight(40)
        btn_exit.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                border-radius: 5px;
                padding: 10px;
                border: none;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        """)
        btn_exit.clicked.connect(self.close)
        
        # Add widgets to layout
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(20)
        layout.addWidget(btn1)
        layout.addWidget(btn2)
        layout.addStretch()
        layout.addWidget(btn_exit)
        
        central_widget.setLayout(layout)
        
        # Set window background
        self.setStyleSheet("QMainWindow { background-color: #ecf0f1; }")
        
    def open_knights_tour(self):
        self.knight_window = KnightsTourWindow()
        self.knight_window.show()
        
    def open_lis(self):
        self.lis_window = LISWindow()
        self.lis_window.show()


def main():
    app = QApplication(sys.argv)
    window = MainMenu()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
