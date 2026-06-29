from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import ( QWidget, QLabel, QPushButton, QLineEdit, QVBoxLayout, QHBoxLayout,
    QTableWidget, QTableWidgetItem, QMessageBox, QFrame, QTextEdit, QDialog, QFormLayout)
from api.api_methods import (get_all_students, get_student_by_id, delete_student,
    search_students, update_student)

class UsersView(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.load_students()

    # UI
    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        title = QLabel("Student Management")
        title.setStyleSheet("""
        font-size:22px;
        font-weight:bold;""")
        main_layout.addWidget(title)

        # SEARCH BAR
        search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search Student...")
        search_btn = QPushButton("Search")
        refresh_btn = QPushButton("Refresh")
        search_btn.clicked.connect(self.perform_search)
        refresh_btn.clicked.connect(self.load_students)
        search_layout.addWidget(self.search_input)
        search_layout.addWidget(search_btn)
        search_layout.addWidget(refresh_btn)
        main_layout.addLayout(search_layout)

        # CONTENT
        content_layout = QHBoxLayout()

        # TABLE
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Student ID", "Name", "Course", "Phone", "Email"])
        self.table.itemSelectionChanged.connect(self.load_profile)
        content_layout.addWidget(self.table,3)

        # PROFILE PANEL
        profile_frame = QFrame()
        profile_frame.setObjectName("ProfileCard")
        profile_layout = QVBoxLayout(profile_frame)
        profile_title = QLabel("Student Profile")
        profile_title.setStyleSheet("""
        font-size:18px;
        font-weight:bold;""")
        profile_layout.addWidget(profile_title)
        self.photo_label = QLabel()
        self.photo_label.setFixedSize(180, 180)
        self.photo_label.setAlignment(Qt.AlignCenter)
        self.photo_label.setText("No Photo")
        self.photo_label.setStyleSheet("""
        border:1px solid gray;
        border-radius:10px;""")
        profile_layout.addWidget(self.photo_label, alignment=Qt.AlignCenter)
        self.name_label = QLabel("Name :")
        self.course_label = QLabel("Course :")
        self.phone_label = QLabel("Phone :")
        self.email_label = QLabel("Email :")
        self.guardian_label = QLabel("Guardian :")
        profile_layout.addWidget(self.name_label)
        profile_layout.addWidget(self.course_label)
        profile_layout.addWidget(self.phone_label)
        profile_layout.addWidget(self.email_label)
        profile_layout.addWidget(self.guardian_label)
        notes_title = QLabel("Address")
        self.address_box = QTextEdit()
        self.address_box.setReadOnly(True)
        profile_layout.addWidget(notes_title)
        profile_layout.addWidget(self.address_box)

        # BUTTONS
        edit_btn = QPushButton("Edit Student")
        delete_btn = QPushButton("Delete Student")
        edit_btn.clicked.connect(self.edit_selected)
        delete_btn.clicked.connect(self.delete_selected)
        profile_layout.addWidget(edit_btn)
        profile_layout.addWidget(delete_btn)
        profile_layout.addStretch()
        content_layout.addWidget(profile_frame,3)
        main_layout.addLayout(content_layout)

    # LOAD STUDENTS
    def load_students(self):
        students = get_all_students()
        self.populate_table(students)

    # TABLE POPULATION
    def populate_table(self,students):
        self.table.setRowCount(len(students))
        for row, student in enumerate(students):
            self.table.setItem(row,0,QTableWidgetItem(student.get("id","")))
            self.table.setItem(row,1, QTableWidgetItem(student.get("name","")))
            self.table.setItem(row,2,QTableWidgetItem(student.get("course","")))
            self.table.setItem(row,3,QTableWidgetItem(student.get("phone","")))
            self.table.setItem(row,4,QTableWidgetItem(student.get("email","")))

    # SEARCH
    def perform_search(self):
        query = (self.search_input.text().strip())
        if not query:
            self.load_students()
            return
        students = search_students(query)
        self.populate_table(students)

    # PROFILE
    def load_profile(self):
        row = self.table.currentRow()
        if row < 0:
            return
        student_id = (self.table.item(row,0).text())
        student = (get_student_by_id(student_id))
        if not student:
            return
        self.current_student = student
        self.name_label.setText(f"Name : {student.get('name','')}")
        self.course_label.setText(f"Course : {student.get('course','')}")
        self.phone_label.setText(f"Phone : {student.get('phone','')}")
        self.email_label.setText(f"Email : {student.get('email','')}")
        self.guardian_label.setText(f"Guardian : {student.get('guardian_name','')}")
        self.address_box.setText(student.get("address",""))
        photo = student.get("photo","")
        if photo and Path(photo).exists():
            pixmap = QPixmap(photo)
            self.photo_label.setPixmap(pixmap.scaled( 180, 180, Qt.KeepAspectRatio))
        else:
            self.photo_label.setPixmap(QPixmap())
            self.photo_label.setText("No Photo")


    def edit_selected(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self,"Edit","Select a student first.")
            return
        student_id = (self.table.item(row, 0).text())
        student = get_student_by_id(student_id)
        if not student:
            return
        dialog = QDialog(self)
        dialog.setWindowTitle(f"Edit {student_id}")
        layout = QFormLayout(dialog)
        name_input = QLineEdit(student.get("name", ""))
        phone_input = QLineEdit(student.get("phone", ""))
        email_input = QLineEdit(student.get("email", ""))
        course_input = QLineEdit(student.get("course", ""))
        batch_input = QLineEdit(student.get("batch", ""))
        fee_input = QLineEdit(student.get("total_fee", ""))
        address_input = QTextEdit(student.get("address", ""))
        layout.addRow("Name",name_input)
        layout.addRow("Phone",phone_input)
        layout.addRow("Email",email_input)
        layout.addRow("Course",course_input)
        layout.addRow("Batch",batch_input)
        layout.addRow("Total Fee",fee_input)
        layout.addRow("Address",address_input)
        save_btn = QPushButton("Save Changes")
        layout.addRow(save_btn)

        def save_changes():
            student["name"] = (name_input.text())
            student["phone"] = (phone_input.text())
            student["email"] = (email_input.text())
            student["course"] = (course_input.text())
            student["batch"] = (batch_input.text())
            student["total_fee"] = (fee_input.text())
            student["address"] = (address_input.toPlainText())
            update_student(student_id,student)
            QMessageBox.information(self,"Success","Student updated successfully.")
            dialog.accept()
            self.load_students()

        save_btn.clicked.connect(save_changes)
        dialog.exec()

    # DELETE
    def delete_selected(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self,"Delete","Select a student first.")
            return
        student_id = (self.table.item(row,0).text())
        reply = QMessageBox.question(self,"Delete Student",f"Delete {student_id} ?")
        if reply != QMessageBox.Yes:
            return
        delete_student(student_id)
        QMessageBox.information(self,"Success","Student deleted successfully.")
        self.load_students()