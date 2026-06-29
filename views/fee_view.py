from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout,QFormLayout, QLabel,
    QPushButton, QComboBox, QLineEdit, QMessageBox, QTableWidget, QTableWidgetItem)
from api.api_methods import (get_all_students, record_payment, get_fee_record, get_fee_summary)

class FeeView(QWidget):
    def __init__(self):
        super().__init__()
        self.students = []
        self.setup_ui()
        self.load_students()

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        title = QLabel("Fee Collection")
        title.setStyleSheet("font-size:18px;font-weight:bold;")
        main_layout.addWidget(title)

        # FORM
        form = QFormLayout()
        self.student_combo = QComboBox()
        self.student_combo.currentIndexChanged.connect(self.load_student_data)
        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("Enter Amount")
        self.payment_mode = QComboBox()
        self.payment_mode.addItems(["Cash", "UPI", "Bank Transfer", "Card"])
        form.addRow("Student", self.student_combo)
        form.addRow("Amount", self.amount_input)
        form.addRow("Payment Mode", self.payment_mode)
        main_layout.addLayout(form)

        # SUMMARY
        self.summary_label = QLabel()
        self.summary_label.setStyleSheet("""
            font-size:14px;
            padding:8px;
            border:1px solid gray;""")
        main_layout.addWidget(self.summary_label)

        # BUTTONS
        btn_layout = QHBoxLayout()
        save_btn = QPushButton("Record Payment")
        save_btn.clicked.connect(self.save_payment)
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_student_data)
        btn_layout.addWidget(save_btn)
        btn_layout.addWidget(refresh_btn)
        main_layout.addLayout(btn_layout)

        # PAYMENT HISTORY
        history_label = QLabel("Payment History")
        history_label.setStyleSheet("font-weight:bold;")
        main_layout.addWidget(history_label)
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Date", "Amount", "Mode", "Status"])
        main_layout.addWidget(self.table)

    # LOAD STUDENTS
    def load_students(self):
        self.students = get_all_students()
        self.student_combo.clear()
        for student in self.students:
            self.student_combo.addItem(f"{student['id']} - {student['name']}", student["id"])
        self.load_student_data()

    # LOAD DATA
    def load_student_data(self):
        if not self.students:
            return
        student_id = self.student_combo.currentData()
        if not student_id:
            return
        summary = get_fee_summary(student_id)
        self.summary_label.setText(
            f"Total Fee: ₹{summary.get('total_fee',0)}\n"
            f"Paid: ₹{summary.get('paid',0)}\n"
            f"Balance: ₹{summary.get('balance',0)}\n"
            f"Status: {summary.get('status','')}")

        payments = get_fee_record(student_id)
        self.table.setRowCount(len(payments))
        for row, payment in enumerate(payments):
            self.table.setItem(row,0,QTableWidgetItem(payment.get("payment_date", "")))
            self.table.setItem(row,1,QTableWidgetItem(str(payment.get("amount_paid",0))))
            self.table.setItem(row,2,QTableWidgetItem(payment.get("payment_mode","")))
            self.table.setItem(row,3,QTableWidgetItem(payment.get("status","")))

    # SAVE PAYMENT
    def save_payment(self):
        student_id = self.student_combo.currentData()
        if not student_id:
            return
        try:
            amount = float(self.amount_input.text())

        except:
            QMessageBox.warning(self,"Invalid","Enter valid amount.")
            return
        mode = self.payment_mode.currentText()
        record_payment(student_id,amount,mode,["Current Month"])
        QMessageBox.information(self,"Success","Payment Recorded")
        self.amount_input.clear()
        self.load_student_data()