from pathlib import Path
import shutil
from PySide6.QtCore import Qt, QDate
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (QWidget, QLabel, QPushButton, QLineEdit, QTextEdit, QComboBox,
    QDateEdit, QFileDialog, QFormLayout,QVBoxLayout,QHBoxLayout, QFrame, QScrollArea, QMessageBox)
from api.api_methods import (generate_student_id, get_all_students,save_json,STUDENTS_FILE)

class AdmissionView(QWidget):
    def __init__(self):
        super().__init__()
        # Upload paths
        self.photo_file = ""
        self.signature_file = ""
        self.aadhaar_file = ""
        self.marksheet10_file = ""
        self.marksheet12_file = ""
        self.certificate_file = ""
        self.setup_ui()

    # UI
    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        container = QWidget()
        scroll.setWidget(container)
        content_layout = QHBoxLayout(container)

        # LEFT PANEL
        left_panel = QFrame()
        left_panel.setFixedWidth(280)
        left_panel.setStyleSheet("""
        QFrame{
            border-radius:12px;
            padding:10px;
        }""")
        left_layout = QVBoxLayout(left_panel)
        title = QLabel("Student Documents")
        title.setStyleSheet("""font-size:16px;font-weight:bold;""")
        left_layout.addWidget(title)

        # PHOTO PREVIEW
        self.photo_preview = QLabel()
        self.photo_preview.setFixedSize(220,220)
        self.photo_preview.setAlignment(Qt.AlignCenter)
        self.photo_preview.setText("Student Photo")
        self.photo_preview.setStyleSheet("""border:2px dashed gray;border-radius:10px;""")
        left_layout.addWidget(self.photo_preview,alignment=Qt.AlignCenter)

        # UPLOAD BUTTONS
        self.photo_btn = QPushButton("Upload Photo")
        self.signature_btn = QPushButton("Upload Signature")
        self.aadhaar_btn = QPushButton("Upload Aadhaar")
        self.marksheet10_btn = QPushButton("Upload 10th Marksheet")
        self.marksheet12_btn = QPushButton("Upload 12th Marksheet")
        self.certificate_btn = QPushButton("Upload Certificate")

        left_layout.addWidget(self.photo_btn)
        left_layout.addWidget(self.signature_btn)
        left_layout.addWidget(self.aadhaar_btn)
        left_layout.addWidget(self.marksheet10_btn)
        left_layout.addWidget(self.marksheet12_btn)
        left_layout.addWidget(self.certificate_btn)
        left_layout.addStretch()

        # RIGHT PANEL
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        heading = QLabel("Student Admission Form")
        heading.setStyleSheet("""font-size:22px;font-weight:bold;""")
        right_layout.addWidget(heading)

        # PERSONAL INFORMATION
        personal_frame = QFrame()
        personal_frame.setStyleSheet("""
        QFrame{
            border-radius:12px;
            padding:10px;}""")

        personal_layout = QFormLayout(personal_frame)
        personal_title = QLabel("Personal Information")
        personal_title.setStyleSheet("""font-size:16px;font-weight:bold;""")

        self.name_input = QLineEdit()
        self.dob_input = QDateEdit()
        self.dob_input.setDate(QDate.currentDate())
        self.gender_input = QComboBox()
        self.gender_input.addItems(["Male", "Female", "Other"])
        self.blood_input = QComboBox()
        self.blood_input.addItems(["A+","A-","B+","B-","AB+","AB-","O+","O-"])
        self.aadhaar_input = QLineEdit()
        self.phone_input = QLineEdit()
        self.email_input = QLineEdit()
        self.address_input = QTextEdit()
        self.address_input.setFixedHeight(80)

        personal_layout.addRow(personal_title)
        personal_layout.addRow("Full Name", self.name_input)
        personal_layout.addRow("Date Of Birth", self.dob_input)
        personal_layout.addRow("Gender", self.gender_input)
        personal_layout.addRow("Blood Group", self.blood_input)
        personal_layout.addRow("Aadhaar No.", self.aadhaar_input)
        personal_layout.addRow("Phone", self.phone_input)
        personal_layout.addRow("Email", self.email_input)
        personal_layout.addRow("Address", self.address_input)
        right_layout.addWidget(personal_frame)

        # ACADEMIC INFORMATION
        academic_frame = QFrame()
        academic_frame.setStyleSheet("""
        QFrame{
            border-radius:12px;
            padding:10px;}""")

        academic_layout = QFormLayout(academic_frame)
        academic_title = QLabel("Academic Information")
        academic_title.setStyleSheet("""
        font-size:16px;
        font-weight:bold;
        """)

        self.course_input = QLineEdit()
        self.batch_input = QLineEdit()
        self.roll_input = QLineEdit()
        self.admission_date_input = QDateEdit()
        self.admission_date_input.setDate(QDate.currentDate())
        self.previous_school_input = (QLineEdit())
        self.qualification_input = (QLineEdit())

        academic_layout.addRow(academic_title)
        academic_layout.addRow("Course", self.course_input)
        academic_layout.addRow("Batch", self.batch_input)
        academic_layout.addRow("Roll Number", self.roll_input)
        academic_layout.addRow("Admission Date", self.admission_date_input)
        academic_layout.addRow("Previous School", self.previous_school_input)
        academic_layout.addRow("Qualification", self.qualification_input)

        # GUARDIAN INFORMATION
        guardian_frame = QFrame()
        guardian_frame.setStyleSheet("""
        QFrame{
            border-radius:12px;
            padding:10px;
        }""")
        guardian_layout = QFormLayout(guardian_frame)
        guardian_title = QLabel("Guardian Information")
        guardian_title.setStyleSheet("""
        font-size:16px;
        font-weight:bold;""")
        self.guardian_name_input = QLineEdit()
        self.relation_input = QLineEdit()
        self.guardian_phone_input = QLineEdit()
        self.occupation_input = QLineEdit()
        guardian_layout.addRow(guardian_title)
        guardian_layout.addRow("Guardian Name", self.guardian_name_input)
        guardian_layout.addRow("Relation", self.relation_input)
        guardian_layout.addRow("Guardian Phone", self.guardian_phone_input)
        guardian_layout.addRow("Occupation",self.occupation_input)

        # FEE INFORMATION
        fee_frame = QFrame()
        fee_frame.setStyleSheet("""
        QFrame{
            border-radius:12px;
            padding:10px;
        }
        """)
        fee_layout = QFormLayout(fee_frame)
        fee_title = QLabel("Fee Structure")
        fee_title.setStyleSheet("""
        font-size:16px;
        font-weight:bold;
        """)
        self.total_fee_input = QLineEdit()
        self.emi_input = QLineEdit()
        self.frequency_input = QComboBox()
        self.frequency_input.addItems(["Monthly", "Quarterly", "Yearly"])
        self.due_day_input = QLineEdit()
        fee_layout.addRow(fee_title)
        fee_layout.addRow("Total Fee",self.total_fee_input)
        fee_layout.addRow("EMI Amount",self.emi_input)
        fee_layout.addRow("EMI Frequency", self.frequency_input)
        fee_layout.addRow("Due Day", self.due_day_input)
        right_layout.addWidget(fee_frame)

        self.photo_btn.clicked.connect(self.upload_photo)
        self.signature_btn.clicked.connect(lambda: self.pick_file("signature_file"))
        self.aadhaar_btn.clicked.connect(lambda: self.pick_file("aadhaar_file"))
        self.marksheet10_btn.clicked.connect(lambda: self.pick_file("marksheet10_file"))
        self.marksheet12_btn.clicked.connect(lambda: self.pick_file("marksheet12_file"))
        self.certificate_btn.clicked.connect(lambda: self.pick_file("certificate_file"))

        right_layout.addWidget(guardian_frame)
        right_layout.addWidget(academic_frame)
        button_layout = QHBoxLayout()
        save_btn = QPushButton("Save Admission")
        clear_btn = QPushButton("Clear Form")
        save_btn.clicked.connect(self.save_admission)
        clear_btn.clicked.connect(self.clear_form)
        button_layout.addWidget(save_btn)
        right_layout.addLayout(button_layout)
        button_layout.addWidget(clear_btn)

        content_layout.addWidget(left_panel)
        content_layout.addWidget(right_panel)
        main_layout.addWidget(scroll)

    def upload_photo(self):
        path, _ = QFileDialog.getOpenFileName(self,"Select Photo","","Images (*.png *.jpg *.jpeg)")
        if path:
            self.photo_file = path
            pixmap = QPixmap(path)
            self.photo_preview.setPixmap(pixmap.scaled(200,200,Qt.KeepAspectRatio))

    def pick_file(self, attribute):
        path, _ = QFileDialog.getOpenFileName(self,"Select File")
        if path:
            setattr(self, attribute, path)

    # VALIDATION
    def validate_form(self):
        if not self.name_input.text().strip():
            QMessageBox.warning(self,"Validation","Student Name is required.")
            return False
        phone = self.phone_input.text().strip()
        if len(phone) != 10 or not phone.isdigit():
            QMessageBox.warning(self,"Validation","Phone number must contain 10 digits.")
            return False
        guardian_phone = (self.guardian_phone_input.text().strip())
        if guardian_phone:
            if (len(guardian_phone) != 10 or not guardian_phone.isdigit()):
                QMessageBox.warning(self,"Validation","Guardian phone must contain 10 digits.")
                return False

        aadhaar = self.aadhaar_input.text().strip()
        if len(aadhaar) != 12 or not aadhaar.isdigit():
            QMessageBox.warning(self,"Validation","Aadhaar must contain 12 digits.")
            return False
        email = self.email_input.text().strip()
        if "@" not in email:
            QMessageBox.warning(self,"Validation","Invalid email address.")
            return False
        return True

    # FILE SAVE
    def save_uploaded_file(self, student_id, source_file, target_name):
        if not source_file:
            return ""
        uploads_root = Path("uploads")
        student_folder = (uploads_root / student_id)
        student_folder.mkdir(parents=True, exist_ok=True)
        destination = (student_folder / target_name)
        shutil.copy2(source_file, destination)
        return str(destination)

    # SAVE ADMISSION
    def save_admission(self):
        if not self.validate_form():
            return
        student_data = {"name": self.name_input.text().strip(),
                        "dob": self.dob_input.date().toString("yyyy-MM-dd"),
                        "gender": self.gender_input.currentText(),
                        "blood_group": self.blood_input.currentText(),
                        "aadhaar": self.aadhaar_input.text().strip(),
                        "phone": self.phone_input.text().strip(),
                        "email": self.email_input.text().strip(),
                        "address": self.address_input.toPlainText(),
                        "course": self.course_input.text().strip(),
                        "batch": self.batch_input.text().strip(),
                        "roll_no": self.roll_input.text().strip(),
                        "admission_date":self.admission_date_input.date().toString("yyyy-MM-dd"),
                        "previous_school": self.previous_school_input.text().strip(),
                        "qualification": self.qualification_input.text().strip(),
                        "guardian_name": self.guardian_name_input.text().strip(),
                        "relation": self.relation_input.text().strip(),
                        "guardian_phone": self.guardian_phone_input.text().strip(),
                        "occupation": self.occupation_input.text().strip(),
                        "total_fee": self.total_fee_input.text().strip(),
                        "emi_amount": self.emi_input.text().strip(),
                        "emi_frequency": self.frequency_input.currentText(),
                        "due_day": self.due_day_input.text().strip()}

        try:
            student_id = generate_student_id()

            # SAVE DOCUMENTS
            student_data["photo"] = (self.save_uploaded_file(student_id,
                    self.photo_file,"photo.jpg"))

            student_data["signature"] = (self.save_uploaded_file(student_id,
                    self.signature_file,"signature.png"))

            student_data["aadhaar_file"] = (self.save_uploaded_file(student_id,
                    self.aadhaar_file,"aadhaar.pdf"))

            student_data["marksheet10"] = (self.save_uploaded_file(student_id,
                    self.marksheet10_file,"marksheet10.pdf"))

            student_data["marksheet12"] = (self.save_uploaded_file(student_id,
                    self.marksheet12_file,"marksheet12.pdf"))

            student_data["certificate"] = (self.save_uploaded_file(student_id,
                    self.certificate_file,"certificate.pdf"))

            # ADD ID
            student_data["id"] = student_id

            # SAVE TO STUDENTS.JSON
            students = get_all_students()
            students.append(student_data)
            save_json(STUDENTS_FILE,students)
            QMessageBox.information(self,"Success",f"Student Added Successfully\n\nID : {student_id}")
            self.clear_form()
        except Exception as e:
            QMessageBox.critical(self,"Error",str(e))

    # CLEAR FORM
    def clear_form(self):
        self.name_input.clear()
        self.aadhaar_input.clear()
        self.phone_input.clear()
        self.email_input.clear()
        self.address_input.clear()
        self.course_input.clear()
        self.batch_input.clear()
        self.roll_input.clear()
        self.previous_school_input.clear()
        self.qualification_input.clear()
        self.guardian_name_input.clear()
        self.relation_input.clear()
        self.guardian_phone_input.clear()
        self.occupation_input.clear()
        self.total_fee_input.clear()
        self.emi_input.clear()
        self.due_day_input.clear()
        self.photo_preview.setText("Student Photo")
        self.photo_preview.setPixmap(QPixmap())
        self.photo_file = ""
        self.signature_file = ""
        self.aadhaar_file = ""
        self.marksheet10_file = ""
        self.marksheet12_file = ""
        self.certificate_file = ""