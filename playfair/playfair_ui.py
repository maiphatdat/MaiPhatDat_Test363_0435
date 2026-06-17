import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QTextEdit, QMessageBox

# --- THUẬT TOÁN PLAY FAIR ---
def prepare_input(text):
    text = text.upper().replace("J", "I").replace(" ", "")
    prepared = ""
    i = 0
    while i < len(text):
        prepared += text[i]
        if i + 1 < len(text) and text[i] == text[i+1]:
            prepared += 'X'
            i += 1
        elif i + 1 < len(text):
            prepared += text[i+1]
            i += 2
        else:
            prepared += 'X'
            i += 1
    return prepared

def generate_matrix(key):
    key = key.upper().replace("J", "I").replace(" ", "")
    matrix = []
    used_chars = set()
    for char in key + "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if char not in used_chars:
            matrix.append(char)
            used_chars.add(char)
    return [matrix[i:i+5] for i in range(0, 25, 5)]

def find_position(matrix, char):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == char:
                return r, c
    return -1, -1

def playfair_cipher(text, key, decrypt=False):
    matrix = generate_matrix(key)
    text = prepare_input(text) if not decrypt else text.upper().replace(" ", "")
    result = ""
    shift = -1 if decrypt else 1

    for i in range(0, len(text), 2):
        r1, c1 = find_position(matrix, text[i])
        r2, c2 = find_position(matrix, text[i+1])

        if r1 == r2:
            result += matrix[r1][(c1 + shift) % 5] + matrix[r2][(c2 + shift) % 5]
        elif c1 == c2:
            result += matrix[(r1 + shift) % 5][c1] + matrix[(r2 + shift) % 5][c2]
        else:
            result += matrix[r1][c2] + matrix[r2][c1]
    return result

# --- GIAO DIỆN PYQT5 ---
class PlayfairApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Mã hoá Play Fair - Mai Phát Đạt 363')
        self.resize(500, 350)

        # Layout chính
        layout = QVBoxLayout()

        # Input Text
        self.lbl_text = QLabel('Nhập Text (Plain/Cipher):', self)
        self.txt_input = QLineEdit(self)
        layout.addWidget(self.lbl_text)
        layout.addWidget(self.txt_input)

        # Input Key
        self.lbl_key = QLabel('Nhập Key:', self)
        self.txt_key = QLineEdit(self)
        layout.addWidget(self.lbl_key)
        layout.addWidget(self.txt_key)

        # Nút bấm
        btn_layout = QHBoxLayout()
        self.btn_encrypt = QPushButton('Mã hóa', self)
        self.btn_decrypt = QPushButton('Giải mã', self)
        
        # Thêm màu cho nút
        self.btn_encrypt.setStyleSheet("background-color: lightblue; font-weight: bold; padding: 5px;")
        self.btn_decrypt.setStyleSheet("background-color: lightgreen; font-weight: bold; padding: 5px;")

        self.btn_encrypt.clicked.connect(self.encrypt_text)
        self.btn_decrypt.clicked.connect(self.decrypt_text)

        btn_layout.addWidget(self.btn_encrypt)
        btn_layout.addWidget(self.btn_decrypt)
        layout.addLayout(btn_layout)

        # Output Result
        self.lbl_result = QLabel('Kết quả:', self)
        self.txt_result = QTextEdit(self)
        self.txt_result.setReadOnly(True)
        self.txt_result.setStyleSheet("font-size: 14px; font-weight: bold;")
        layout.addWidget(self.lbl_result)
        layout.addWidget(self.txt_result)

        self.setLayout(layout)

    def encrypt_text(self):
        text = self.txt_input.text()
        key = self.txt_key.text()
        if not text or not key:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập Text và Key")
            return
        res = playfair_cipher(text, key, False)
        self.txt_result.setPlainText(res)

    def decrypt_text(self):
        text = self.txt_input.text()
        key = self.txt_key.text()
        if not text or not key:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập Text và Key")
            return
        res = playfair_cipher(text, key, True)
        self.txt_result.setPlainText(res)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = PlayfairApp()
    ex.show()
    sys.exit(app.exec_())