import sys
import binascii
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QTextEdit, QMessageBox

# Import thư viện mã hóa ECC thật
from ecies.utils import generate_eth_key
from ecies import encrypt as ecc_encrypt, decrypt as ecc_decrypt

class ECCApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.priv_key = None
        self.pub_key = None

    def initUI(self):
        self.setWindowTitle('Mã hoá ECC - Mai Phát Đạt 363')
        self.resize(500, 450)
        layout = QVBoxLayout()

        self.btn_gen = QPushButton('Tạo cặp khóa ECC', self)
        self.btn_gen.setStyleSheet("background-color: yellow; font-weight: bold; padding: 8px;")
        self.btn_gen.clicked.connect(self.generate_keys)
        layout.addWidget(self.btn_gen)

        self.lbl_pub = QLabel('Public Key:')
        self.txt_pub = QTextEdit()
        self.txt_pub.setFixedHeight(50)
        layout.addWidget(self.lbl_pub)
        layout.addWidget(self.txt_pub)

        self.lbl_priv = QLabel('Private Key:')
        self.txt_priv = QTextEdit()
        self.txt_priv.setFixedHeight(50)
        layout.addWidget(self.lbl_priv)
        layout.addWidget(self.txt_priv)

        self.lbl_text = QLabel('Nhập Text (Cần mã hóa/giải mã):')
        self.txt_input = QLineEdit()
        layout.addWidget(self.lbl_text)
        layout.addWidget(self.txt_input)

        btn_layout = QHBoxLayout()
        self.btn_enc = QPushButton('Mã hóa', self)
        self.btn_dec = QPushButton('Giải mã', self)
        self.btn_enc.setStyleSheet("background-color: lightblue; font-weight: bold; padding: 5px;")
        self.btn_dec.setStyleSheet("background-color: lightgreen; font-weight: bold; padding: 5px;")
        self.btn_enc.clicked.connect(self.encrypt_text)
        self.btn_dec.clicked.connect(self.decrypt_text)
        btn_layout.addWidget(self.btn_enc)
        btn_layout.addWidget(self.btn_dec)
        layout.addLayout(btn_layout)

        self.lbl_res = QLabel('Kết quả:')
        self.txt_res = QTextEdit()
        layout.addWidget(self.lbl_res)
        layout.addWidget(self.txt_res)

        self.setLayout(layout)

    def generate_keys(self):
        try:
            # Thuật toán sinh cặp khóa ECC thật
            eth_k = generate_eth_key()
            self.priv_key = eth_k.to_hex()
            self.pub_key = eth_k.public_key.to_hex()

            self.txt_pub.setPlainText(self.pub_key)
            self.txt_priv.setPlainText(self.priv_key)
            QMessageBox.information(self, "Thành công", "Đã tạo cặp khóa ECC thật!")
        except Exception as e:
            QMessageBox.warning(self, "Lỗi", "Không thể tạo khóa: " + str(e))

    def encrypt_text(self):
        pt = self.txt_input.text()
        if not pt or not self.pub_key:
            QMessageBox.warning(self, "Lỗi", "Vui lòng bấm tạo khóa và nhập Text!")
            return
        try:
            # Mã hóa ECIES thật
            ciphertext = ecc_encrypt(self.pub_key, pt.encode('utf-8'))
            res = binascii.hexlify(ciphertext).decode('utf-8')
            self.txt_res.setPlainText(res)
        except Exception as e:
            QMessageBox.warning(self, "Lỗi mã hóa", str(e))

    def decrypt_text(self):
        # Lấy văn bản mã hóa từ ô input
        ct_hex = self.txt_input.text()
        if not ct_hex or not self.priv_key:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập Ciphertext vào ô Text và đảm bảo có Private Key!")
            return
        try:
            # Giải mã ECIES thật
            ciphertext = binascii.unhexlify(ct_hex)
            plaintext = ecc_decrypt(self.priv_key, ciphertext)
            self.txt_res.setPlainText(plaintext.decode('utf-8'))
        except Exception as e:
            QMessageBox.warning(self, "Lỗi giải mã", "Ciphertext bị sai hoặc Key không đúng!")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = ECCApp()
    ex.show()
    sys.exit(app.exec_())