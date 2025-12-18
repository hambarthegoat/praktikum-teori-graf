"""
Largest Monotonically Increasing Subsequence (LIS)
Mencari subsequence terpanjang yang monoton meningkat
Sequence: 4, 1, 13, 7, 0, 2, 8, 11, 3
"""

import sys
from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QPushButton, QLabel, QSlider, QPlainTextEdit)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont


class TreeNode:
    def __init__(self, value, index, parent=None, is_include=True):
        self.value = value
        self.index = index
        self.parent = parent
        self.children = []
        self.is_include = is_include
        self.is_in_lis = False


class LISWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Largest Monotonically Increasing Subsequence")
        self.setGeometry(50, 50, 1000, 700)
        
        self.sequence = [4, 1, 13, 7, 0, 2, 8, 11, 3]
        self.tree_root = None
        self.all_nodes = []
        
        self.setup_ui()
        
    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout()
        main_layout.setSpacing(8)
        main_layout.setContentsMargins(15, 15, 15, 15)
        
        # Title
        title = QLabel("Largest Monotonically Increasing Subsequence")
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: #2c3e50; padding: 5px;")
        
        # Sequence display
        seq_label = QLabel(f"Sequence: {', '.join(map(str, self.sequence))}")
        seq_label.setFont(QFont("Arial", 12))
        seq_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        seq_label.setStyleSheet("color: #34495e; padding: 8px; background-color: white; border-radius: 5px; max-height: 35px;")
        
        # Tree text widget (ASCII tree)
        self.tree_widget = QPlainTextEdit()
        self.tree_widget.setReadOnly(True)
        self.tree_widget.setFont(QFont("Courier", 9))
        self.tree_widget.setStyleSheet("""
            QPlainTextEdit {
                background-color: #2c3e50;
                color: #ecf0f1;
                border: 2px solid #34495e;
                border-radius: 5px;
                padding: 10px;
            }
        """)
        self.tree_widget.setPlainText("Click 'Build Tree' to visualize the decision tree")
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.btn_build = QPushButton("Build Tree")
        self.btn_build.setFont(QFont("Arial", 11))
        self.btn_build.setMinimumHeight(35)
        self.btn_build.setStyleSheet("""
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
        self.btn_build.clicked.connect(self.build_tree)
        
        self.btn_find_lis = QPushButton("Find LIS")
        self.btn_find_lis.setFont(QFont("Arial", 11))
        self.btn_find_lis.setMinimumHeight(35)
        self.btn_find_lis.setEnabled(False)
        self.btn_find_lis.setStyleSheet("""
            QPushButton {
                background-color: #2ecc71;
                color: white;
                border-radius: 5px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #27ae60;
            }
            QPushButton:disabled {
                background-color: #95a5a6;
            }
        """)
        self.btn_find_lis.clicked.connect(self.find_lis)
        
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
        self.btn_reset.clicked.connect(self.reset)
        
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
        
        button_layout.addWidget(self.btn_build)
        button_layout.addWidget(self.btn_find_lis)
        button_layout.addWidget(self.btn_reset)
        button_layout.addWidget(self.btn_back)
        
        # Status label
        self.status_label = QLabel("Ready to build tree")
        self.status_label.setFont(QFont("Arial", 11))
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setStyleSheet("color: #7f8c8d; padding: 10px;")
        
        # Add all to main layout
        main_layout.addWidget(title)
        main_layout.addWidget(seq_label)
        main_layout.addWidget(self.tree_widget, stretch=1)
        main_layout.addLayout(button_layout)
        main_layout.addWidget(self.status_label)
        
        central_widget.setLayout(main_layout)
        self.setStyleSheet("QMainWindow { background-color: #ecf0f1; }")
        
    def build_tree(self):
        self.btn_build.setEnabled(False)
        self.btn_find_lis.setEnabled(False)
        self.status_label.setText("Building tree...")
        
        # Build tree structure
        self.tree_root = TreeNode("Start", -1)
        self.all_nodes = []
        
        # Start building from index 0
        self.build_tree_recursive(self.tree_root, 0, [])
        
        # Generate ASCII tree
        tree_lines = []
        tree_lines.append("═" * 80)
        tree_lines.append("  DECISION TREE - Longest Increasing Subsequence")
        tree_lines.append("═" * 80)
        tree_lines.append("")
        tree_lines.append(f"  Original Sequence: [{', '.join(map(str, self.sequence))}]")
        tree_lines.append("")
        tree_lines.append("  Note:")
        tree_lines.append("    • Tree shows all possible increasing subsequences")
        tree_lines.append("    • Each branch represents including that element")
        tree_lines.append("")
        tree_lines.append("─" * 80)
        tree_lines.append("")
        
        self.generate_tree_text(self.tree_root, "", True, tree_lines, [])
        
        tree_text = "\n".join(tree_lines)
        self.tree_widget.setPlainText(tree_text)
        
        self.status_label.setText("Tree built! Click 'Find LIS' to find the solution")
        self.btn_build.setEnabled(True)
        self.btn_find_lis.setEnabled(True)
    
    def build_tree_recursive(self, parent, index, current_sequence):
        if index >= len(self.sequence):
            return
        
        current_val = self.sequence[index]
        
        # Branch 1: Include current element if it maintains increasing order
        if not current_sequence or current_val > current_sequence[-1]:
            node_include = TreeNode(current_val, index, parent, is_include=True)
            parent.children.append(node_include)
            self.all_nodes.append(node_include)
            self.build_tree_recursive(node_include, index + 1, current_sequence + [current_val])
        
        # Branch 2: Skip current element (continue without adding to children - just recurse)
        self.build_tree_recursive(parent, index + 1, current_sequence)
    
    def generate_tree_text(self, node, prefix, is_last, lines, path):
        if node.index == -1:
            lines.append("Start")
        else:
            connector = "└── " if is_last else "├── "
            lines.append(prefix + connector + f"{node.value}")
        
        if node.index == -1:
            child_prefix = ""
        else:
            child_prefix = prefix + ("    " if is_last else "│   ")
        
        for i, child in enumerate(node.children):
            is_last_child = (i == len(node.children) - 1)
            self.generate_tree_text(child, child_prefix, is_last_child, lines, path + [node.value] if node.is_include else path)
    
    def find_lis(self):
        self.btn_find_lis.setEnabled(False)
        self.status_label.setText("Finding LIS...")
        
        # Find LIS using dynamic programming
        lis_length, lis_sequence = self.calculate_lis()
        
        # Display result in status
        result_msg = f"✓ LIS Found! Length: {lis_length} | Sequence: {lis_sequence}"
        self.status_label.setText(result_msg)
        self.status_label.setStyleSheet("color: #27ae60; font-weight: bold; padding: 10px; background-color: #d5f4e6; border-radius: 5px;")
        
        self.btn_find_lis.setEnabled(True)
    
    def calculate_lis(self):
        n = len(self.sequence)
        dp = [1] * n
        parent = [-1] * n
        
        for i in range(1, n):
            for j in range(i):
                if self.sequence[j] < self.sequence[i] and dp[j] + 1 > dp[i]:
                    dp[i] = dp[j] + 1
                    parent[i] = j
        
        max_length = max(dp)
        max_index = dp.index(max_length)
        
        lis = []
        current = max_index
        while current != -1:
            lis.append(self.sequence[current])
            current = parent[current]
        
        lis.reverse()
        return max_length, lis
    
    def reset(self):
        self.tree_root = None
        self.all_nodes = []
        self.tree_widget.setPlainText("Click 'Build Tree' to visualize the decision tree")
        self.status_label.setText("Ready to build tree")
        self.status_label.setStyleSheet("color: #7f8c8d; padding: 10px;")
        self.btn_build.setEnabled(True)
        self.btn_find_lis.setEnabled(False)
