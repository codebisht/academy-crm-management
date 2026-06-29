DARK_THEME = """
QMainWindow{
    background:#1E1E1E;
}

QWidget{
    background:#1E1E1E;
    color:white;
    font-family:Segoe UI;
    font-size:11pt;
}

QPushButton{
    background:#2563EB;
    color:white;
    border:none;
    border-radius:10px;
    padding:10px;
}

QPushButton:hover{
    background:#1D4ED8;
}

QLineEdit,
QTextEdit,
QComboBox,
QDateEdit{
    background:#2D2D2D;
    color:white;
    border:1px solid #555;
    border-radius:8px;
    padding:6px;
}

QTableWidget{
    background:#2D2D2D;
    color:white;
    gridline-color:#444;
}

QHeaderView::section{
    background:#333333;
    color:white;
}

QLabel{
    color:white;
}

QScrollArea{
    border:none;
}

QFrame{
    background:#252525;
    border-radius:10px;
}
"""

LIGHT_THEME = """
QMainWindow{
    background:#F4F7FC;
}

QWidget{
    background:#F4F7FC;
    color:black;
    font-family:Segoe UI;
    font-size:11pt;
}

QPushButton{
    background:#2563EB;
    color:white;
    border:none;
    border-radius:10px;
    padding:10px;
}

QPushButton:hover{
    background:#1D4ED8;
}

QLineEdit,
QTextEdit,
QComboBox,
QDateEdit{
    background:white;
    color:black;
    border:1px solid #D1D5DB;
    border-radius:8px;
    padding:6px;
}

QTableWidget{
    background:white;
    color:black;
}

QHeaderView::section{
    background:#E5E7EB;
    color:black;
}

QLabel{
    color:black;
}

QFrame{
    background:white;
    border-radius:10px;
}
"""