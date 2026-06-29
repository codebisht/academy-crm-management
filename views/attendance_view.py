from PySide6.QtCore import Qt, QDate, QTime
from PySide6.QtWidgets import (QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout,QComboBox,
    QDateEdit, QTableWidget,QTableWidgetItem, QMessageBox, QFrame, QTimeEdit)
from api.api_methods import (get_all_students, mark_attendance, get_attendance, get_attendance_by_date)

class AttendanceView(QWidget):
    def __init__(self):
        super().__init__()
        self.students = []
        self.setup_ui()
        self.load_students()
        self.load_attendance()

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        title = QLabel("Attendance Management")
        title.setStyleSheet("""
        font-size:22px;
        font-weight:bold;""")
        main_layout.addWidget(title)

        # STATS CARDS
        stats_layout = QHBoxLayout()
        self.present_card = self.create_card("Present","0")
        self.absent_card = self.create_card("Absent","0")
        self.late_card = self.create_card("Late","0")
        stats_layout.addWidget(self.present_card)
        stats_layout.addWidget(self.absent_card)
        stats_layout.addWidget(self.late_card)
        main_layout.addLayout(stats_layout)

        # ATTENDANCE FORM
        form_layout = QHBoxLayout()
        self.date_input = QDateEdit()
        self.time_input = QTimeEdit()
        self.time_input.setTime(QTime.currentTime())
        self.date_input.setCalendarPopup(True)
        self.date_input.setDate(QDate.currentDate())
        self.student_combo = QComboBox()
        self.status_combo = QComboBox()
        self.status_combo.addItems(["Present","Absent","Late"])
        mark_btn = QPushButton("Mark Attendance")
        present_all_btn = QPushButton("Present All")
        present_all_btn.clicked.connect(self.present_all_students)
        mark_btn.clicked.connect(self.save_attendance)
        form_layout.addWidget(self.date_input)
        form_layout.addWidget(self.time_input)
        form_layout.addWidget(self.student_combo)
        form_layout.addWidget(self.status_combo)
        form_layout.addWidget(mark_btn)
        form_layout.addWidget(present_all_btn)
        main_layout.addLayout(form_layout)

        # FILTER BAR
        filter_layout = QHBoxLayout()
        self.filter_date = QDateEdit()
        self.from_time = QTimeEdit()
        self.from_time.setTime(QTime(0, 0))
        self.to_time = QTimeEdit()
        self.to_time.setTime(QTime(23, 59))
        self.filter_date.setCalendarPopup(True)
        self.filter_date.setDate(QDate.currentDate())
        filter_btn = QPushButton("Filter Date")
        self.course_filter = QComboBox()
        self.batch_filter = QComboBox()
        self.course_filter.addItem("All Courses")
        self.batch_filter.addItem("All Batches")
        filter_btn.clicked.connect(self.filter_attendance)
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_attendance)
        filter_layout.addWidget(self.filter_date)
        filter_layout.addWidget(QLabel("From"))
        filter_layout.addWidget(self.from_time)
        filter_layout.addWidget(QLabel("To"))
        filter_layout.addWidget(self.to_time)
        filter_layout.addWidget(self.course_filter)
        filter_layout.addWidget(self.batch_filter)
        filter_layout.addWidget(filter_btn)
        filter_layout.addWidget(refresh_btn)
        present_all_btn = QPushButton("Present All")
        present_all_btn.clicked.connect(self.present_all_students)
        main_layout.addLayout(filter_layout)

        # TABLE
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels([
            "Student ID",
            "Student Name",
            "Course",
            "Batch",
            "Time",
            "Status"])
        self.table.horizontalHeader().setStretchLastSection(True)
        main_layout.addWidget(self.table)

    def create_card(self,title,value):
        frame = QFrame()
        frame.setObjectName("StatCard")
        layout = QVBoxLayout(frame)
        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)
        value_label = QLabel(value)
        value_label.setAlignment(Qt.AlignCenter)
        value_label.setStyleSheet("""
        font-size:24px;
        font-weight:bold;""")
        layout.addWidget(title_label)
        layout.addWidget(value_label)
        frame.value_label = value_label
        return frame

    def load_students(self):
        self.students = (get_all_students())
        self.student_combo.clear()
        self.load_filters()
        for student in self.students:
            self.student_combo.addItem(f"{student['id']} - {student['name']}",student)

    def save_attendance(self):
        student = (self.student_combo.currentData())
        if not student:
            QMessageBox.warning(self,"Error","No student selected.")
            return
        date = (self.date_input.date().toString("yyyy-MM-dd"))
        status = (self.status_combo.currentText())
        time = (self.time_input.time().toString("HH:mm"))
        success = mark_attendance(
            student["id"],
            student["name"],
            student.get("course",""),
            student.get("batch",""),
            date,time,status)
        if not success:
            QMessageBox.warning(self,"Duplicate","Attendance already marked.")
            return

        QMessageBox.information(self,"Success","Attendance saved successfully.")
        self.load_attendance()

    def present_all_students(self):
        if not self.students:
            QMessageBox.warning(self,"No Students","No students found.")
            return
        date = (self.date_input.date().toString("yyyy-MM-dd"))
        count = 0
        for student in self.students:
            success = mark_attendance(
                student["id"],
                student["name"],
                student.get("course",""),
                student.get("batch",""),
                date,
                self.time_input.time().toString("HH:mm"),
                "Present")
            if success:
                count += 1
        QMessageBox.information(self,"Attendance",f"{count} students marked Present.")
        self.load_attendance()

    def load_attendance(self):
        records = get_attendance()
        self.populate_table(records)
        self.update_stats(records)

    def filter_attendance(self):
        records = get_attendance()
        date = (self.filter_date.date().toString("yyyy-MM-dd"))
        selected_course = (self.course_filter.currentText())
        selected_batch = (self.batch_filter.currentText())
        from_time = (self.from_time.time().toString("HH:mm"))
        to_time = (self.to_time.time().toString("HH:mm"))
        filtered = []
        for record in records:
            if record.get("date") != date:
                continue
            if (selected_course!= "All Courses"):
                if (record.get("course")!= selected_course):
                    continue
            if (selected_batch!= "All Batches"):
                if (record.get("batch")!= selected_batch):
                    continue

            record_time = record.get("time","00:00")

            if (record_time < from_time or record_time > to_time):
                continue
            filtered.append(record)

        self.populate_table(filtered)
        self.update_stats(filtered)

    def populate_table(self,records):
        self.table.setRowCount(len(records))
        for row, record in enumerate(records):
            self.table.setItem(row,0,QTableWidgetItem(record.get("student_id","")))
            self.table.setItem(row,1,QTableWidgetItem(record.get("student_name","")))
            self.table.setItem(row,2,QTableWidgetItem(record.get("course","")))
            self.table.setItem(row,3,QTableWidgetItem(record.get("batch","")))
            self.table.setItem(row,4,QTableWidgetItem(record.get("time","")))
            self.table.setItem(row,5,QTableWidgetItem(record.get("status","")))

    def update_stats(self,records):
        present = 0
        absent = 0
        late = 0
        for record in records:
            status = (record["status"].lower())
            if status == "present":
                present += 1
            elif status == "absent":
                absent += 1
            elif status == "late":
                late += 1

        self.present_card.value_label.setText(str(present))
        self.absent_card.value_label.setText(str(absent))
        self.late_card.value_label.setText(str(late))

    def load_filters(self):
        courses = set()
        batches = set()
        for student in self.students:
            courses.add(student.get("course",""))
            batches.add(student.get("batch",""))
        self.course_filter.clear()
        self.batch_filter.clear()
        self.course_filter.addItem("All Courses")
        self.batch_filter.addItem("All Batches")
        self.course_filter.addItems(sorted(courses))
        self.batch_filter.addItems(sorted(batches))

    def present_all_students(self):
        date = (self.date_input.date().toString("yyyy-MM-dd"))
        time = (self.time_input.time().toString("HH:mm"))
        count = 0
        for student in self.students:
            success = mark_attendance(
                student["id"],
                student["name"],
                student.get("course",""),
                student.get("batch",""),
                date,
                time,
                "Present")

            if success:
                count += 1
        QMessageBox.information(self,"Success",f"{count} students marked present.")
        self.load_attendance()