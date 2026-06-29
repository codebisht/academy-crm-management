import sys
from PySide6.QtWidgets import QApplication
from views.login_view import LoginView
from api.api_methods import (load_json, SETTINGS_FILE)
from assets.themes import (DARK_THEME, LIGHT_THEME)

def main():
    app = QApplication(sys.argv)
    settings = load_json(SETTINGS_FILE)
    if settings.get("theme") == "Dark":
        app.setStyleSheet(DARK_THEME)
    else:
        app.setStyleSheet(LIGHT_THEME)
    window = LoginView()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()