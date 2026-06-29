from pathlib import Path
import json
from PySide6.QtWidgets import (QWidget, QLabel, QPushButton, QVBoxLayout, QFormLayout,
    QLineEdit, QTextEdit, QComboBox, QFileDialog, QMessageBox, QHBoxLayout)
from api.api_methods import (load_json, save_json, SETTINGS_FILE)
from PySide6.QtWidgets import QApplication
from assets.themes import (DARK_THEME, LIGHT_THEME)

class SettingsView(QWidget):
    def __init__(self):
        super().__init__()
        self.logo_path = ""
        self.setup_ui()
        self.load_settings()

    # UI
    def setup_ui(self):
        layout = QVBoxLayout(self)
        title = QLabel("System Settings")
        title.setStyleSheet("""
        font-size:22px;
        font-weight:bold;""")
        layout.addWidget(title)
        form = QFormLayout()
        self.academy_name = QLineEdit()
        self.address = QTextEdit()
        self.address.setFixedHeight(80)
        self.phone = QLineEdit()
        self.email = QLineEdit()
        self.theme_btn = QPushButton()
        self.theme_btn.clicked.connect(self.toggle_theme)
        self.logo = QLineEdit()
        self.logo.setReadOnly(True)
        logo_btn = QPushButton("Browse Logo")
        logo_btn.clicked.connect(self.select_logo)
        logo_layout = QHBoxLayout()
        logo_layout.addWidget(self.logo)
        logo_layout.addWidget(logo_btn)
        form.addRow("Academy Name",self.academy_name)
        form.addRow("Address", self.address)
        form.addRow("Phone", self.phone)
        form.addRow("Email", self.email)
        form.addRow("Theme",self.theme_btn)
        form.addRow("Logo", logo_layout)
        layout.addLayout(form)

        # BUTTONS
        button_layout = QHBoxLayout()
        save_btn = QPushButton("Save Settings")
        save_btn.clicked.connect(self.save_settings)
        backup_btn = QPushButton("Backup Data")
        backup_btn.clicked.connect(self.backup_data)
        button_layout.addWidget(save_btn)
        button_layout.addWidget(backup_btn)
        layout.addLayout(button_layout)
        layout.addStretch()

    # LOGO
    def select_logo(self):
        file_path, _ = (QFileDialog.getOpenFileName(self,"Select Logo","",
                "Images (*.png *.jpg *.jpeg)"))
        if file_path:
            self.logo_path = file_path
            self.logo.setText(file_path)

    # LOAD
    def load_settings(self):
        settings = load_json(SETTINGS_FILE)
        if not settings:
            return
        self.academy_name.setText(settings.get("academy_name", ""))
        self.address.setText(settings.get("address", ""))
        self.phone.setText(settings.get("phone",""))
        self.email.setText(settings.get("email", ""))
        self.current_theme = settings.get("theme", "Light")
        self.theme_btn.setText(
            f"Switch To {'Dark' if self.current_theme == 'Light' else 'Light'} Mode")
        self.logo.setText(settings.get("logo", ""))

    # SAVE
    def save_settings(self):
        settings = {"academy_name": self.academy_name.text(),
                    "address": self.address.toPlainText(),
                    "phone":self.phone.text(),
                    "email": self.email.text(),
                    "theme": self.current_theme,
                    "logo": self.logo.text()}
        save_json(SETTINGS_FILE, settings)
        if self.theme.currentText() == "Dark":
            QApplication.instance().setStyleSheet(DARK_THEME)
        else:
            QApplication.instance().setStyleSheet(LIGHT_THEME)
        QMessageBox.information(self,"Success","Settings Saved")

    # BACKUP
    def backup_data(self):
        try:
            backup_dir = Path("backup")
            backup_dir.mkdir(exist_ok=True)
            files = [
                "students.json",
                "fees.json",
                "attendance.json",
                "users.json",
                "settings.json"]
            for file_name in files:
                source = (Path("data")/ file_name)
                destination = (backup_dir/ file_name)
                if source.exists():
                    destination.write_text(source.read_text(encoding="utf-8"),encoding="utf-8")
            QMessageBox.information(self,"Backup","Backup Created Successfully")
        except Exception as e:
            QMessageBox.critical(self,"Error", str(e))

    def toggle_theme(self):
        if self.current_theme == "Light":
            self.current_theme = "Dark"
            QApplication.instance().setStyleSheet(DARK_THEME)
        else:
            self.current_theme = "Light"
            QApplication.instance().setStyleSheet(LIGHT_THEME)
        self.theme_btn.setText(
            f"Switch To {'Dark' if self.current_theme == 'Light' else 'Light'} Mode")
        settings = load_json(SETTINGS_FILE)
        settings["theme"] = (self.current_theme)
        save_json(SETTINGS_FILE, settings)