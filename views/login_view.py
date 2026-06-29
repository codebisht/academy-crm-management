from PySide6.QtWidgets import (QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QMessageBox)
from PySide6.QtCore import Qt, QTimer
from api.api_methods import authenticate_user


class LoginView(QWidget):

    def __init__(self):
        super().__init__()
        self.failed_attempts = 0
        self.lock_timer = QTimer()
        self.lock_time = 30
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("Academy CRM Login")
        self.resize(450, 350)
        layout = QVBoxLayout(self)
        title = QLabel("Academy CRM")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size:24px;font-weight:bold;")
        self.username = QLineEdit()
        self.username.setPlaceholderText("Username")
        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.Password)
        self.login_btn = QPushButton("Login")
        self.login_btn.clicked.connect(self.login)
        self.status_label = QLabel("")
        self.status_label.setAlignment(Qt.AlignCenter)
        layout.addStretch()
        layout.addWidget(title)
        layout.addWidget(self.username)
        layout.addWidget(self.password)
        layout.addWidget(self.login_btn)
        layout.addWidget(self.status_label)
        layout.addStretch()

    def login(self):
        username = self.username.text().strip()
        password = self.password.text().strip()
        user = authenticate_user(username, password)
        if user:
            from views.main_window import MainWindow
            self.main_window = MainWindow(user)
            self.main_window.show()
            self.close()
        else:
            self.failed_attempts += 1
            QMessageBox.warning(self,"Login Failed",
                f"Invalid credentials\nAttempts: {self.failed_attempts}/3")

            if self.failed_attempts >= 3:
                QMessageBox.warning(self,"Locked",
                    "Too many failed attempts.\nTry again in 30 seconds.")
                self.lock_time = 30
                self.lock_login()

    def unlock_login(self):
        self.failed_attempts = 0
        self.login_btn.setEnabled(True)
        self.status_label.setText("")
        QMessageBox.information(self,"Unlocked",
            "You can try logging in again.")

    def lock_login(self):
        self.login_btn.setEnabled(False)
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_countdown)
        self.timer.start(1000)

    def update_countdown(self):
        self.lock_time -= 1
        self.status_label.setText(f"Locked for {self.lock_time} seconds")
        if self.lock_time <= 0:
            self.timer.stop()
            self.lock_time = 30
            self.failed_attempts = 0
            self.login_btn.setEnabled(True)
            self.status_label.setText("")