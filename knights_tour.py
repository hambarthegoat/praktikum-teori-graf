"""
The Knight's Tour Problem
Menyelesaikan perjalanan kuda pada papan catur 8x8
"""

import sys
from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QPushButton, QLabel, QComboBox, QSlider, QGridLayout,
                             QMessageBox)
from PyQt6.QtCore import Qt, QTimer, QPoint
from PyQt6.QtGui import QPainter, QColor, QPen, QFont
import random


class ChessBoard(QWidget):
    def __init__(self):
        super().__init__()
        self.board_size = 8
        self.cell_size = 60
        self.board = [[-1 for _ in range(self.board_size)] for _ in range(self.board_size)]
        self.path = []
        self.current_step = 0
        self.selected_row = None
        self.selected_col = None
        self.offset_x = 50
        self.offset_y = 50
        self.setMinimumSize(self.cell_size * self.board_size + 100, 
                          self.cell_size * self.board_size + 100)
        self.setMouseTracking(True)
        self.hover_row = None
        self.hover_col = None
        self.closed_tour_possible = set()
        self.show_closed_tour_hints = False
        self.is_closed_tour = False
    
    def get_chess_notation(self, row, col):
        columns = 'abcdefgh'
        return f"{columns[col]}{8 - row}"
    
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        offset_x = self.offset_x
        offset_y = self.offset_y
        
        for row in range(self.board_size):
            for col in range(self.board_size):
                x = offset_x + col * self.cell_size
                y = offset_y + row * self.cell_size
                
                if (row + col) % 2 == 0:
                    painter.fillRect(x, y, self.cell_size, self.cell_size, QColor(240, 217, 181))
                else:
                    painter.fillRect(x, y, self.cell_size, self.cell_size, QColor(181, 136, 99))
                
                if self.show_closed_tour_hints and (row, col) not in self.closed_tour_possible:
                    painter.fillRect(x, y, self.cell_size, self.cell_size, QColor(231, 76, 60, 120))
                
                if self.selected_row == row and self.selected_col == col:
                    painter.fillRect(x, y, self.cell_size, self.cell_size, QColor(52, 152, 219, 150))
                elif self.hover_row == row and self.hover_col == col:
                    painter.fillRect(x, y, self.cell_size, self.cell_size, QColor(52, 152, 219, 80))
                
                if self.board[row][col] != -1:
                    step_num = self.board[row][col]
                    
                    if step_num == self.current_step - 1:
                        painter.fillRect(x, y, self.cell_size, self.cell_size, QColor(46, 204, 113, 180))
                    
                    painter.setPen(QPen(QColor(52, 73, 94), 2))
                    painter.setBrush(QColor(52, 152, 219, 150))
                    painter.drawEllipse(x + 10, y + 10, self.cell_size - 20, self.cell_size - 20)
                    
                    painter.setPen(QColor(255, 255, 255))
                    painter.setFont(QFont("Arial", 12, QFont.Weight.Bold))
                    painter.drawText(x, y, self.cell_size, self.cell_size,
                                   Qt.AlignmentFlag.AlignCenter, str(step_num + 1))
        
        if len(self.path) > 1:
            painter.setPen(QPen(QColor(231, 76, 60), 3))
            for i in range(len(self.path) - 1):
                if self.path[i + 1][2] > self.current_step:
                    break
                row1, col1, _ = self.path[i]
                row2, col2, _ = self.path[i + 1]
                
                x1 = offset_x + col1 * self.cell_size + self.cell_size // 2
                y1 = offset_y + row1 * self.cell_size + self.cell_size // 2
                x2 = offset_x + col2 * self.cell_size + self.cell_size // 2
                y2 = offset_y + row2 * self.cell_size + self.cell_size // 2
                
                painter.drawLine(x1, y1, x2, y2)
            
            if self.is_closed_tour and self.current_step >= len(self.path):
                painter.setPen(QPen(QColor(46, 204, 113), 4, Qt.PenStyle.DashLine))
                last_row, last_col, _ = self.path[-1]
                first_row, first_col, _ = self.path[0]
                
                x1 = offset_x + last_col * self.cell_size + self.cell_size // 2
                y1 = offset_y + last_row * self.cell_size + self.cell_size // 2
                x2 = offset_x + first_col * self.cell_size + self.cell_size // 2
                y2 = offset_y + first_row * self.cell_size + self.cell_size // 2
                
                painter.drawLine(x1, y1, x2, y2)
        
        if self.path and self.current_step > 0:
            row, col, _ = self.path[min(self.current_step - 1, len(self.path) - 1)]
            x = offset_x + col * self.cell_size
            y = offset_y + row * self.cell_size
            
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(46, 204, 113))
            painter.drawEllipse(x + 15, y + 15, self.cell_size - 30, self.cell_size - 30)
            
            painter.setPen(QColor(255, 255, 255))
            painter.setFont(QFont("Arial", 20, QFont.Weight.Bold))
            painter.drawText(x, y, self.cell_size, self.cell_size,
                           Qt.AlignmentFlag.AlignCenter, "🐴")
        
        painter.setPen(QColor(44, 62, 80))
        painter.setFont(QFont("Arial", 10, QFont.Weight.Bold))
        
        columns = 'abcdefgh'
        for col in range(self.board_size):
            x = offset_x + col * self.cell_size
            painter.drawText(x, offset_y - 20, self.cell_size, 15,
                           Qt.AlignmentFlag.AlignCenter, columns[col])
            painter.drawText(x, offset_y + self.board_size * self.cell_size + 5, 
                           self.cell_size, 15,
                           Qt.AlignmentFlag.AlignCenter, columns[col])
        
        for row in range(self.board_size):
            y = offset_y + row * self.cell_size
            rank = str(8 - row)
            painter.drawText(offset_x - 30, y, 25, self.cell_size,
                           Qt.AlignmentFlag.AlignCenter, rank)
            painter.drawText(offset_x + self.board_size * self.cell_size + 5, y, 
                           25, self.cell_size,
                           Qt.AlignmentFlag.AlignCenter, rank)
    
    def set_board(self, board, path):
        self.board = board
        self.path = path
        self.current_step = 0
        self.update()
    
    def set_step(self, step):
        self.current_step = step
        self.update()
    
    def set_closed_tour_mode(self, enabled, possible_squares=None):
        self.show_closed_tour_hints = enabled
        if possible_squares is not None:
            self.closed_tour_possible = possible_squares
        self.update()
    
    def set_is_closed_tour(self, is_closed):
        self.is_closed_tour = is_closed
        self.update()
    
    def mousePressEvent(self, event):
        x = event.position().x()
        y = event.position().y()
        
        col = int((x - self.offset_x) / self.cell_size)
        row = int((y - self.offset_y) / self.cell_size)
        
        if 0 <= row < self.board_size and 0 <= col < self.board_size:
            if self.show_closed_tour_hints and (row, col) not in self.closed_tour_possible:
                return
            
            self.selected_row = row
            self.selected_col = col
            self.update()
            if self.parent():
                parent_widget = self.parent()
                while parent_widget and not isinstance(parent_widget, KnightsTourWindow):
                    parent_widget = parent_widget.parent()
                if parent_widget:
                    parent_widget.on_square_selected(row, col)
    
    def mouseMoveEvent(self, event):
        x = event.position().x()
        y = event.position().y()
        
        col = int((x - self.offset_x) / self.cell_size)
        row = int((y - self.offset_y) / self.cell_size)
        
        if 0 <= row < self.board_size and 0 <= col < self.board_size:
            if self.show_closed_tour_hints and (row, col) not in self.closed_tour_possible:
                if self.hover_row is not None or self.hover_col is not None:
                    self.hover_row = None
                    self.hover_col = None
                    self.update()
            elif self.hover_row != row or self.hover_col != col:
                self.hover_row = row
                self.hover_col = col
                self.update()
        else:
            if self.hover_row is not None or self.hover_col is not None:
                self.hover_row = None
                self.hover_col = None
                self.update()


class KnightsTourWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("The Knight's Tour Problem")
        self.setGeometry(100, 100, 800, 820)
        
        self.solver = KnightsTourSolver()
        self.animation_timer = QTimer()
        self.animation_timer.timeout.connect(self.animate_step)
        self.animation_speed = 200  # milliseconds
        self.is_animating = False
        
        self.setup_ui()
        
    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout()
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(15, 15, 15, 15)
        
        # Title
        title = QLabel("The Knight's Tour Problem")
        title.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: #2c3e50; padding: 5px;")
        
        # Chess board
        self.board_widget = ChessBoard()
        
        # Selected position display
        self.selected_pos_label = QLabel("Click on a square to select starting position")
        self.selected_pos_label.setFont(QFont("Arial", 11))
        self.selected_pos_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.selected_pos_label.setStyleSheet("""
            background-color: white; 
            padding: 8px; 
            border-radius: 5px;
            border: 2px solid #3498db;
            color: #2c3e50;
            max-height: 35px;
        """)
        
        # Controls
        control_layout = QHBoxLayout()
        
        # Tour type
        type_layout = QVBoxLayout()
        type_label = QLabel("Tour Type:")
        type_label.setFont(QFont("Arial", 10, QFont.Weight.Bold))
        self.type_combo = QComboBox()
        self.type_combo.addItems(["Open Tour", "Closed Tour"])
        self.type_combo.setFont(QFont("Arial", 10))
        self.type_combo.currentTextChanged.connect(self.on_tour_type_changed)
        type_layout.addWidget(type_label)
        type_layout.addWidget(self.type_combo)
        
        # Speed control
        speed_layout = QVBoxLayout()
        speed_label = QLabel("Animation Speed:")
        speed_label.setFont(QFont("Arial", 10, QFont.Weight.Bold))
        self.speed_slider = QSlider(Qt.Orientation.Horizontal)
        self.speed_slider.setMinimum(1)
        self.speed_slider.setMaximum(10)
        self.speed_slider.setValue(5)
        self.speed_slider.valueChanged.connect(self.update_speed)
        self.speed_label = QLabel("Medium")
        self.speed_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        speed_layout.addWidget(speed_label)
        speed_layout.addWidget(self.speed_slider)
        speed_layout.addWidget(self.speed_label)
        
        control_layout.addLayout(type_layout)
        control_layout.addStretch()
        control_layout.addLayout(speed_layout)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.btn_solve = QPushButton("Solve")
        self.btn_solve.setFont(QFont("Arial", 11))
        self.btn_solve.setMinimumHeight(35)
        self.btn_solve.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                border-radius: 5px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        self.btn_solve.clicked.connect(self.solve_tour)
        
        self.btn_reset = QPushButton("Reset")
        self.btn_reset.setFont(QFont("Arial", 11))
        self.btn_reset.setMinimumHeight(35)
        self.btn_reset.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                border-radius: 5px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        """)
        self.btn_reset.clicked.connect(self.reset_board)
        
        self.btn_back = QPushButton("← Back to Menu")
        self.btn_back.setFont(QFont("Arial", 10))
        self.btn_back.setMinimumHeight(35)
        self.btn_back.setStyleSheet("""
            QPushButton {
                background-color: #95a5a6;
                color: white;
                border-radius: 5px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #7f8c8d;
            }
        """)
        self.btn_back.clicked.connect(self.close)
        
        button_layout.addWidget(self.btn_solve)
        button_layout.addWidget(self.btn_reset)
        button_layout.addWidget(self.btn_back)
        
        # Status label
        self.status_label = QLabel("Ready")
        self.status_label.setFont(QFont("Arial", 11))
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setStyleSheet("color: #7f8c8d; padding: 10px;")
        
        # Add all to main layout
        main_layout.addWidget(title)
        main_layout.addWidget(self.selected_pos_label)
        main_layout.addWidget(self.board_widget)
        main_layout.addLayout(control_layout)
        main_layout.addLayout(button_layout)
        main_layout.addWidget(self.status_label)
        
        central_widget.setLayout(main_layout)
        self.setStyleSheet("QMainWindow { background-color: #ecf0f1; }")
        
    def update_speed(self, value):
        speeds = {
            1: (1000, "Very Slow"),
            2: (500, "Slow"),
            3: (300, "Slow"),
            4: (200, "Medium"),
            5: (150, "Medium"),
            6: (100, "Medium"),
            7: (75, "Fast"),
            8: (50, "Fast"),
            9: (25, "Very Fast"),
            10: (10, "Very Fast")
        }
        self.animation_speed, label = speeds[value]
        self.speed_label.setText(label)
        # Update timer interval jika sedang animasi
        if self.is_animating and self.animation_timer.isActive():
            self.animation_timer.setInterval(self.animation_speed)
        
    def on_square_selected(self, row, col):
        """Called when user clicks on a square"""
        chess_notation = self.board_widget.get_chess_notation(row, col)
        self.selected_pos_label.setText(f"Starting Position: {chess_notation.upper()} (Row {row}, Col {col})")
        self.selected_pos_label.setStyleSheet("""
            background-color: #2ecc71; 
            padding: 10px; 
            border-radius: 5px;
            border: 2px solid #27ae60;
            color: white;
            font-weight: bold;
        """)
    
    def solve_tour(self):
        if self.is_animating:
            return
        
        # Check if starting position is selected
        if self.board_widget.selected_row is None or self.board_widget.selected_col is None:
            QMessageBox.warning(self, "No Starting Position", 
                              "Please click on a square to select the starting position first!")
            return
            
        # Get starting position
        start_row = self.board_widget.selected_row
        start_col = self.board_widget.selected_col
        
        # Get tour type
        is_closed = self.type_combo.currentText() == "Closed Tour"
        
        # If closed tour requested, check if this square can do it
        if is_closed and (start_row, start_col) not in self.board_widget.closed_tour_possible:
            reply = QMessageBox.question(self, "Closed Tour Not Possible",
                f"A closed tour from {self.board_widget.get_chess_notation(start_row, start_col).upper()} is not possible.\n\n"
                f"Red highlighted squares cannot perform closed tours.\n"
                f"Would you like to see an open tour instead?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            
            if reply == QMessageBox.StandardButton.No:
                return
            is_closed = False  # Change to open tour
        
        self.status_label.setText("Solving... Please wait")
        self.btn_solve.setEnabled(False)
        
        # Solve
        success, board, path, is_actually_closed = self.solver.solve(start_row, start_col, is_closed)
        
        if success:
            # If user requested closed tour but solution is open, show warning
            if is_closed and not is_actually_closed:
                reply = QMessageBox.question(self, "Closed Tour Not Possible",
                    f"A closed tour from this position is not possible.\n\n"
                    f"Would you like to see an open tour instead?",
                    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
                
                if reply == QMessageBox.StandardButton.No:
                    self.status_label.setText("Cancelled - No closed tour available")
                    self.btn_solve.setEnabled(True)
                    return
            
            self.board_widget.set_board(board, path)
            self.board_widget.set_is_closed_tour(is_actually_closed)
            self.is_animating = True
            self.animation_timer.start(self.animation_speed)
            tour_type = "Closed" if is_actually_closed else "Open"
            chess_pos = self.board_widget.get_chess_notation(start_row, start_col).upper()
            self.status_label.setText(f"Solution found! ({tour_type} Tour from {chess_pos}) - {len(path)} moves")
        else:
            QMessageBox.warning(self, "No Solution", 
                              "Could not find a solution for the selected configuration.")
            self.status_label.setText("No solution found")
            self.btn_solve.setEnabled(True)
            
    def animate_step(self):
        self.board_widget.current_step += 1
        
        # For closed tour, add one extra step to show return to start
        max_steps = len(self.board_widget.path) + (1 if self.board_widget.is_closed_tour else 0)
        
        if self.board_widget.current_step > max_steps:
            self.animation_timer.stop()
            self.is_animating = False
            self.btn_solve.setEnabled(True)
            tour_type = "Closed tour" if self.board_widget.is_closed_tour else "Tour"
            self.status_label.setText(f"Animation complete! ({tour_type})")
            return
            
        self.board_widget.update()
        
    def on_tour_type_changed(self, tour_type):
        """Handle tour type change - show closed tour hints"""
        if tour_type == "Closed Tour":
            self.status_label.setText("Computing closed tour possibilities...")
            # Compute which squares can do closed tour
            closed_tour_squares = self.solver.find_closed_tour_squares()
            self.board_widget.set_closed_tour_mode(True, closed_tour_squares)
            self.status_label.setText(f"Red squares cannot perform closed tours ({len(closed_tour_squares)}/{64} can)")
        else:
            self.board_widget.set_closed_tour_mode(False)
            self.status_label.setText("Ready")
    
    def reset_board(self):
        self.animation_timer.stop()
        self.is_animating = False
        self.board_widget.set_board([[-1 for _ in range(8)] for _ in range(8)], [])
        self.board_widget.selected_row = None
        self.board_widget.selected_col = None
        self.board_widget.set_is_closed_tour(False)
        self.selected_pos_label.setText("Click on a square to select starting position")
        self.selected_pos_label.setStyleSheet("""
            background-color: white; 
            padding: 8px; 
            border-radius: 5px;
            border: 2px solid #3498db;
            color: #2c3e50;
        """)
        # Restore closed tour hints if in closed tour mode
        if self.type_combo.currentText() == "Closed Tour":
            self.on_tour_type_changed("Closed Tour")
        else:
            self.status_label.setText("Board reset. Ready to solve.")
        self.btn_solve.setEnabled(True)


class KnightsTourSolver:
    def __init__(self):
        self.board_size = 8
        self.dx = [2, 1, -1, -2, -2, -1, 1, 2]
        self.dy = [1, 2, 2, 1, -1, -2, -2, -1]
        self._closed_tour_cache = None
    
    def find_closed_tour_squares(self):
        if self._closed_tour_cache is not None:
            return self._closed_tour_cache
        
        closed_tour_squares = set()
        
        for row in range(8):
            for col in range(8):
                board = [[-1 for _ in range(self.board_size)] for _ in range(self.board_size)]
                path = []
                if self._quick_closed_tour_check(row, col, board, path):
                    closed_tour_squares.add((row, col))
        
        self._closed_tour_cache = closed_tour_squares
        return closed_tour_squares
    
    def _quick_closed_tour_check(self, start_x, start_y, board, path):
        if self.solve_warnsdorff(start_x, start_y, 0, board, path, randomize=False):
            last_x, last_y, _ = path[-1]
            for i in range(8):
                nx, ny = last_x + self.dx[i], last_y + self.dy[i]
                if nx == start_x and ny == start_y:
                    return True
        return False
        
    def is_safe(self, x, y, board):
        return (0 <= x < self.board_size and 
                0 <= y < self.board_size and 
                board[x][y] == -1)
    
    def count_onward_moves(self, x, y, board):
        count = 0
        for i in range(8):
            nx, ny = x + self.dx[i], y + self.dy[i]
            if self.is_safe(nx, ny, board):
                count += 1
        return count
    
    def solve(self, start_x, start_y, closed_tour=False):
        board = [[-1 for _ in range(self.board_size)] for _ in range(self.board_size)]
        path = []
        
        success = self.solve_warnsdorff(start_x, start_y, 0, board, path)
        
        is_actually_closed = False
        if success:
            last_x, last_y, _ = path[-1]
            for i in range(8):
                nx, ny = last_x + self.dx[i], last_y + self.dy[i]
                if nx == start_x and ny == start_y:
                    is_actually_closed = True
                    break
            
            if closed_tour and not is_actually_closed:
                for attempt in range(5):
                    board = [[-1 for _ in range(self.board_size)] for _ in range(self.board_size)]
                    path = []
                    if self.solve_warnsdorff(start_x, start_y, 0, board, path, randomize=True):
                        last_x, last_y, _ = path[-1]
                        for i in range(8):
                            nx, ny = last_x + self.dx[i], last_y + self.dy[i]
                            if nx == start_x and ny == start_y:
                                is_actually_closed = True
                                break
                        if is_actually_closed:
                            break
            
            if is_actually_closed:
                path.append((start_x, start_y, len(path)))
        
        return success, board, path, is_actually_closed
    
    def solve_warnsdorff(self, x, y, move_count, board, path, randomize=False):
        board[x][y] = move_count
        path.append((x, y, move_count))
        
        if move_count == self.board_size * self.board_size - 1:
            return True
        
        moves = []
        for i in range(8):
            nx, ny = x + self.dx[i], y + self.dy[i]
            if self.is_safe(nx, ny, board):
                priority = self.count_onward_moves(nx, ny, board)
                moves.append((priority, nx, ny))
        
        moves.sort()
        
        if randomize and len(moves) > 1:
            import random
            random.shuffle(moves)
        
        for _, nx, ny in moves:
            if self.solve_warnsdorff(nx, ny, move_count + 1, board, path, randomize):
                return True
        
        board[x][y] = -1
        path.pop()
        return False
