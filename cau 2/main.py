import sys
import os

# Ensure the parent directory of this file is in sys.path
# so that import from 'cipher.caesar' works regardless of where the script is executed
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QTextEdit,
    QSlider, QSpinBox, QPushButton, QRadioButton, QHBoxLayout,
    QVBoxLayout, QFrame, QButtonGroup, QMessageBox
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont, QIcon, QClipboard

from cipher.caesar.caesar_cipher import CaesarCipher

class CaesarCipherApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.cipher = CaesarCipher()
        self.initUI()
        
    def initUI(self):
        self.setWindowTitle("Caesar Cipher - Premium Cryptography Sandbox")
        self.resize(850, 620)
        self.setMinimumSize(700, 500)
        
        # Main central widget
        central_widget = QWidget(self)
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(20)
        
        # Header Layout
        header_layout = QVBoxLayout()
        header_layout.setSpacing(2)
        
        self.title_label = QLabel("CAESAR CIPHER", self)
        self.title_label.setObjectName("title_label")
        self.title_label.setAlignment(Qt.AlignCenter)
        
        self.subtitle_label = QLabel("Interactive Cryptography & Cipher Sandbox", self)
        self.subtitle_label.setObjectName("subtitle_label")
        self.subtitle_label.setAlignment(Qt.AlignCenter)
        
        header_layout.addWidget(self.title_label)
        header_layout.addWidget(self.subtitle_label)
        main_layout.addLayout(header_layout)
        
        # Controls Frame (Glassmorphism effect)
        controls_frame = QFrame(self)
        controls_frame.setObjectName("controls_frame")
        controls_frame.setFrameShape(QFrame.StyledPanel)
        
        controls_layout = QHBoxLayout(controls_frame)
        controls_layout.setContentsMargins(20, 15, 20, 15)
        controls_layout.setSpacing(30)
        
        # Mode Selection
        mode_layout = QVBoxLayout()
        mode_layout.setSpacing(8)
        mode_title = QLabel("OPERATION MODE", self)
        mode_title.setObjectName("mode_title")
        mode_title.setStyleSheet("font-weight: bold; color: #9ca3af; font-size: 11px;")
        
        mode_buttons_layout = QHBoxLayout()
        mode_buttons_layout.setSpacing(10)
        
        self.btn_encrypt = QPushButton("Encrypt", self)
        self.btn_encrypt.setObjectName("btn_encrypt")
        self.btn_encrypt.setCheckable(True)
        self.btn_encrypt.setChecked(True)
        
        self.btn_decrypt = QPushButton("Decrypt", self)
        self.btn_decrypt.setObjectName("btn_decrypt")
        self.btn_decrypt.setCheckable(True)
        
        self.mode_group = QButtonGroup(self)
        self.mode_group.addButton(self.btn_encrypt)
        self.mode_group.addButton(self.btn_decrypt)
        self.mode_group.setExclusive(True)
        
        mode_buttons_layout.addWidget(self.btn_encrypt)
        mode_buttons_layout.addWidget(self.btn_decrypt)
        
        mode_layout.addWidget(mode_title)
        mode_layout.addLayout(mode_buttons_layout)
        controls_layout.addLayout(mode_layout, 2)
        
        # Shift Key Slider & Spinbox
        shift_layout = QVBoxLayout()
        shift_layout.setSpacing(8)
        shift_title = QLabel("SHIFT KEY", self)
        shift_title.setObjectName("shift_title")
        shift_title.setStyleSheet("font-weight: bold; color: #9ca3af; font-size: 11px;")
        
        slider_spin_layout = QHBoxLayout()
        slider_spin_layout.setSpacing(15)
        
        self.shift_slider = QSlider(Qt.Horizontal, self)
        self.shift_slider.setObjectName("shift_slider")
        self.shift_slider.setRange(0, 25)
        self.shift_slider.setValue(3)
        
        self.shift_spinbox = QSpinBox(self)
        self.shift_spinbox.setObjectName("shift_spinbox")
        self.shift_spinbox.setRange(0, 25)
        self.shift_spinbox.setValue(3)
        
        slider_spin_layout.addWidget(self.shift_slider, 4)
        slider_spin_layout.addWidget(self.shift_spinbox, 1)
        
        shift_layout.addWidget(shift_title)
        shift_layout.addLayout(slider_spin_layout)
        controls_layout.addLayout(shift_layout, 3)
        
        main_layout.addWidget(controls_frame)
        
        # Editors Container (Horizontal layout)
        editors_layout = QHBoxLayout()
        editors_layout.setSpacing(15)
        
        # Left Panel (Input)
        input_frame = QFrame(self)
        input_frame.setObjectName("editor_frame")
        input_layout = QVBoxLayout(input_frame)
        input_layout.setContentsMargins(10, 10, 10, 10)
        
        self.input_header = QLabel("Plaintext Input", self)
        self.input_header.setObjectName("editor_header")
        self.input_header.setStyleSheet("font-weight: bold; font-size: 12px; color: #8b5cf6;")
        
        self.input_text = QTextEdit(self)
        self.input_text.setPlaceholderText("Enter A-Z text to encrypt/decrypt...")
        
        input_footer_layout = QHBoxLayout()
        self.btn_clear = QPushButton("Clear", self)
        self.btn_clear.setObjectName("btn_action")
        input_footer_layout.addWidget(self.btn_clear)
        input_footer_layout.addStretch()
        
        input_layout.addWidget(self.input_header)
        input_layout.addWidget(self.input_text)
        input_layout.addLayout(input_footer_layout)
        editors_layout.addWidget(input_frame, 5)
        
        # Center column with Swap button
        swap_layout = QVBoxLayout()
        swap_layout.setAlignment(Qt.AlignCenter)
        self.btn_swap = QPushButton("⇄", self)
        self.btn_swap.setObjectName("btn_swap")
        self.btn_swap.setToolTip("Swap input & output text and toggle mode")
        swap_layout.addWidget(self.btn_swap)
        editors_layout.addLayout(swap_layout, 1)
        
        # Right Panel (Output)
        output_frame = QFrame(self)
        output_frame.setObjectName("editor_frame")
        output_layout = QVBoxLayout(output_frame)
        output_layout.setContentsMargins(10, 10, 10, 10)
        
        self.output_header = QLabel("Ciphertext Output", self)
        self.output_header.setObjectName("editor_header")
        self.output_header.setStyleSheet("font-weight: bold; font-size: 12px; color: #06b6d4;")
        
        self.output_text = QTextEdit(self)
        self.output_text.setReadOnly(True)
        self.output_text.setPlaceholderText("Output will appear here automatically...")
        
        output_footer_layout = QHBoxLayout()
        self.btn_copy = QPushButton("Copy Result", self)
        self.btn_copy.setObjectName("btn_action")
        output_footer_layout.addWidget(self.btn_copy)
        output_footer_layout.addStretch()
        
        output_layout.addWidget(self.output_header)
        output_layout.addWidget(self.output_text)
        output_layout.addLayout(output_footer_layout)
        editors_layout.addWidget(output_frame, 5)
        
        main_layout.addLayout(editors_layout)
        
        # Bottom Status Area
        self.status_label = QLabel("Status: Ready", self)
        self.status_label.setObjectName("status_label")
        main_layout.addWidget(self.status_label)
        
        # QSS Stylesheet
        self.setStyleSheet("""
            QMainWindow {
                background-color: #0b0c10;
            }
            
            QWidget {
                color: #c5c6c7;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            
            QLabel#title_label {
                color: #ffffff;
                font-size: 28px;
                font-weight: bold;
                letter-spacing: 2px;
            }
            
            QLabel#subtitle_label {
                color: #66fcf1;
                font-size: 13px;
                font-weight: 300;
                margin-bottom: 5px;
            }
            
            QFrame#controls_frame {
                background-color: #1f2833;
                border: 1px solid rgba(102, 252, 241, 0.2);
                border-radius: 12px;
            }
            
            QFrame#editor_frame {
                background-color: #151a21;
                border: 1px solid #2f3b4c;
                border-radius: 12px;
            }
            
            QTextEdit {
                background-color: transparent;
                border: none;
                color: #ffffff;
                font-family: 'Consolas', 'Courier New', monospace;
                font-size: 14px;
                line-height: 1.5;
            }
            
            QPushButton {
                background-color: #1f2833;
                border: 1px solid #2f3b4c;
                border-radius: 6px;
                color: #c5c6c7;
                font-weight: 600;
                padding: 6px 14px;
            }
            
            QPushButton:hover {
                border-color: #66fcf1;
                color: #66fcf1;
                background-color: rgba(102, 252, 241, 0.05);
            }
            
            QPushButton#btn_encrypt, QPushButton#btn_decrypt {
                font-size: 13px;
                padding: 8px 16px;
                min-width: 90px;
                background-color: #151a21;
                border: 1px solid #2f3b4c;
            }
            
            QPushButton#btn_encrypt:checked {
                background-color: #8b5cf6;
                border-color: #a78bfa;
                color: #ffffff;
            }
            
            QPushButton#btn_decrypt:checked {
                background-color: #06b6d4;
                border-color: #22d3ee;
                color: #ffffff;
            }
            
            QPushButton#btn_swap {
                font-size: 18px;
                border-radius: 20px;
                min-width: 40px;
                max-width: 40px;
                min-height: 40px;
                max-height: 40px;
                padding: 0;
            }
            
            QSlider::groove:horizontal {
                border: 1px solid #2f3b4c;
                height: 6px;
                background: #151a21;
                border-radius: 3px;
            }
            
            QSlider::sub-page:horizontal {
                background: #66fcf1;
                border-radius: 3px;
            }
            
            QSlider::handle:horizontal {
                background: #66fcf1;
                border: 1px solid #66fcf1;
                width: 16px;
                margin-top: -5px;
                margin-bottom: -5px;
                border-radius: 8px;
            }
            
            QSlider::handle:horizontal:hover {
                background: #ffffff;
                border-color: #ffffff;
            }
            
            QSpinBox {
                background-color: #151a21;
                border: 1px solid #2f3b4c;
                border-radius: 6px;
                color: #ffffff;
                padding: 4px 6px;
                font-weight: bold;
                font-size: 13px;
            }
            
            QSpinBox:focus {
                border-color: #66fcf1;
            }
            
            QLabel#status_label {
                font-size: 12px;
                color: #9ca3af;
                padding: 2px;
            }
        """)
        
        # Connections
        self.input_text.textChanged.connect(self.process_cipher)
        
        self.shift_slider.valueChanged.connect(self.shift_spinbox.setValue)
        self.shift_spinbox.valueChanged.connect(self.shift_slider.setValue)
        self.shift_slider.valueChanged.connect(self.process_cipher)
        
        self.btn_encrypt.toggled.connect(self.on_mode_change)
        self.btn_decrypt.toggled.connect(self.on_mode_change)
        
        self.btn_clear.clicked.connect(self.clear_input)
        self.btn_swap.clicked.connect(self.swap_text)
        self.btn_copy.clicked.connect(self.copy_output)
        
        # Setup initial status styling
        self.update_status("Status: Ready", "#9ca3af")
        
    def on_mode_change(self):
        if self.btn_encrypt.isChecked():
            self.input_header.setText("Plaintext Input")
            self.input_header.setStyleSheet("font-weight: bold; font-size: 12px; color: #8b5cf6;")
            self.output_header.setText("Ciphertext Output")
            self.output_header.setStyleSheet("font-weight: bold; font-size: 12px; color: #06b6d4;")
        else:
            self.input_header.setText("Ciphertext Input")
            self.input_header.setStyleSheet("font-weight: bold; font-size: 12px; color: #06b6d4;")
            self.output_header.setText("Plaintext Output")
            self.output_header.setStyleSheet("font-weight: bold; font-size: 12px; color: #8b5cf6;")
        self.process_cipher()
        
    def update_status(self, text, color_hex):
        self.status_label.setText(text)
        self.status_label.setStyleSheet(f"color: {color_hex}; font-size: 12px; font-weight: 500;")

    def process_cipher(self):
        input_str = self.input_text.toPlainText()
        if not input_str:
            self.output_text.setPlainText("")
            self.update_status("Status: Ready", "#9ca3af")
            return
            
        shift = self.shift_spinbox.value()
        is_encrypt = self.btn_encrypt.isChecked()
        
        try:
            if is_encrypt:
                result = self.cipher.encrypt_text(input_str, shift)
            else:
                result = self.cipher.decrypt_text(input_str, shift)
            self.output_text.setPlainText(result)
            self.update_status(f"Status: Success | Output characters: {len(result)}", "#10b981")
        except ValueError as e:
            # Let the user know about the invalid character and display how to correct it
            error_msg = str(e)
            self.output_text.setPlainText("")
            self.update_status(f"Error: {error_msg}. (Note: Only English letters A-Z/a-z are supported)", "#ef4444")
            
    def swap_text(self):
        input_val = self.input_text.toPlainText()
        output_val = self.output_text.toPlainText()
        
        # Block signals to avoid dual translation loops
        self.input_text.blockSignals(True)
        self.btn_encrypt.blockSignals(True)
        self.btn_decrypt.blockSignals(True)
        
        self.input_text.setPlainText(output_val)
        
        # Toggle checked mode
        if self.btn_encrypt.isChecked():
            self.btn_decrypt.setChecked(True)
        else:
            self.btn_encrypt.setChecked(True)
            
        # Re-trigger headers styling based on toggled checkbox
        self.on_mode_change()
            
        self.input_text.blockSignals(False)
        self.btn_encrypt.blockSignals(False)
        self.btn_decrypt.blockSignals(False)
        
        self.process_cipher()
        
    def clear_input(self):
        self.input_text.clear()
        self.input_text.setFocus()
        
    def copy_output(self):
        output_val = self.output_text.toPlainText()
        if output_val:
            clipboard = QApplication.clipboard()
            clipboard.setText(output_val)
            
            # Temporary "Copied!" flash
            prev_status = self.status_label.text()
            prev_style = self.status_label.styleSheet()
            
            self.update_status("Status: Copied to Clipboard!", "#34d399")
            
            QTimer.singleShot(1500, lambda: self.restore_status(prev_status, prev_style))
            
    def restore_status(self, text, style):
        if "Copied to Clipboard!" in self.status_label.text():
            self.status_label.setText(text)
            self.status_label.setStyleSheet(style)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CaesarCipherApp()
    window.show()
    sys.exit(app.exec_())
