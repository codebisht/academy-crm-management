from PySide6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
    QPushButton, QLabel, QStackedWidget, QMessageBox)
from PySide6.QtCore import Qt
from views.dashboard_view import DashboardView
from views.users_view import UsersView
from views.admission_view import AdmissionView
from views.fee_view import FeeView
from views.attendance_view import AttendanceView
from views.settings_view import SettingsView


class MainWindow(QMainWindow):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.setWindowTitle("Academy CRM Management")
        self.resize(1200, 750)
        self.setup_ui()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)

        # SIDEBAR
        sidebar = QWidget()
        sidebar.setFixedWidth(220)
        sidebar_layout = QVBoxLayout(sidebar)
        title = QLabel("Academy CRM")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            font-size:20px;
            font-weight:bold;
            padding:10px;""")
        sidebar_layout.addWidget(title)
        self.btn_dashboard = QPushButton("Dashboard")
        self.btn_users = QPushButton("Users")
        self.btn_admission = QPushButton("Admission")
        self.btn_fee = QPushButton("Fee Collection")
        self.btn_attendance = QPushButton("Attendance")
        self.btn_settings = QPushButton("Settings")

        sidebar_layout.addWidget(self.btn_dashboard)
        sidebar_layout.addWidget(self.btn_users)
        sidebar_layout.addWidget(self.btn_admission)
        sidebar_layout.addWidget(self.btn_fee)
        sidebar_layout.addWidget(self.btn_attendance)
        sidebar_layout.addWidget(self.btn_settings)

        sidebar_layout.addStretch()
        logout_btn = QPushButton("Logout")
        logout_btn.clicked.connect(self.logout)
        sidebar_layout.addWidget(logout_btn)

        # STACKED PAGES
        self.pages = QStackedWidget()
        self.dashboard_page = DashboardView()
        self.users_page = UsersView()
        self.admission_page = AdmissionView()
        self.fee_page = FeeView()
        self.attendance_page = AttendanceView()
        self.settings_page = SettingsView()

        self.pages.addWidget(self.dashboard_page)
        self.pages.addWidget(self.users_page)
        self.pages.addWidget(self.admission_page)
        self.pages.addWidget(self.fee_page)
        self.pages.addWidget(self.attendance_page)
        self.pages.addWidget(self.settings_page)

        # BUTTON CONNECTIONS
        self.btn_dashboard.clicked.connect(lambda: self.pages.setCurrentIndex(0))
        self.btn_users.clicked.connect(lambda: self.pages.setCurrentIndex(1))
        self.btn_admission.clicked.connect(lambda: self.pages.setCurrentIndex(2))
        self.btn_fee.clicked.connect(lambda: self.pages.setCurrentIndex(3))
        self.btn_attendance.clicked.connect(lambda: self.pages.setCurrentIndex(4))
        self.btn_settings.clicked.connect(lambda: self.pages.setCurrentIndex(5))

        # ROLE ACCESS
        role = self.user.get("role", "")
        if role == "teacher":
            self.btn_users.setEnabled(False)
            self.btn_admission.setEnabled(False)
            self.btn_fee.setEnabled(False)
            self.btn_settings.setEnabled(False)
        elif role == "admin":
            self.btn_settings.setEnabled(False)

        # LAYOUT
        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.pages)

    def logout(self):
        reply = QMessageBox.question(self,"Logout","Are you sure you want to logout?")
        if reply == QMessageBox.Yes:
            from views.login_view import LoginView
            self.login_window = LoginView()
            self.login_window.show()
            self.close()


