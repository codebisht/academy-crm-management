from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QFrame, QListWidget, QPushButton)
from api.api_methods import (get_all_students, get_total_students, get_total_revenue,
    get_pending_fees, get_today_attendance, load_json, FEES_FILE)
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure

class StatCard(QFrame):
    def __init__(self, title, value, color):
        super().__init__()
        self.setStyleSheet(f"""
        QFrame {{
            background: white;
            border-left: 5px solid {color};
            border-radius: 15px;
            padding: 10px;}}""")
        layout = QVBoxLayout(self)
        title_label = QLabel(title)
        title_label.setStyleSheet("""
            color:#6B7280;
            font-size:18px;""")
        self.value_label = QLabel(value)
        self.value_label.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
            color:#111827;""")
        layout.addWidget(title_label)
        layout.addWidget(self.value_label)

class RevenueChart(FigureCanvasQTAgg):
    def __init__(self):
        self.figure = Figure(figsize=(5, 3))
        super().__init__(self.figure)
        self.ax = self.figure.add_subplot(111)
        self.draw_chart()

    def draw_chart(self):
        fees = load_json(FEES_FILE)
        monthly_data = {}
        for fee in fees:
            month = fee.get("payment_date","")[:7]
            amount = float(fee.get("amount_paid",0))
            monthly_data[month] = (monthly_data.get(month,0)+ amount)
        months = list(monthly_data.keys())
        revenue = list(monthly_data.values())
        self.ax.clear()
        self.ax.plot(months,revenue,linewidth=4,marker="o")
        self.ax.fill_between(months,revenue,alpha=0.25)
        self.ax.spines['top'].set_visible(False)
        self.ax.spines['right'].set_visible(False)
        self.ax.set_title("Monthly Revenue")
        self.ax.grid(True)
        self.figure.tight_layout()
        self.draw()

class DashboardView(QWidget):
    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.load_dashboard()

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        title = QLabel("Dashboard")
        title.setStyleSheet("""
            font-size:22px;
            font-weight:bold;""")
        main_layout.addWidget(title)

        # KPI CARDS
        cards_layout = QHBoxLayout()
        self.students_card = StatCard("Total Students","0","#2563EB")
        self.revenue_card = StatCard("Revenue","₹0","#10B981")
        self.average_fee_card = StatCard("Average Fee","₹0","#8B5CF6")
        self.pending_card = StatCard("Pending Fees","₹0","#EF4444")
        self.attendance_card = StatCard("Today's Attendance","0","#F59E0B")
        cards_layout.addWidget(self.students_card)
        cards_layout.addWidget(self.revenue_card)
        cards_layout.addWidget(self.average_fee_card)
        cards_layout.addWidget(self.pending_card)
        cards_layout.addWidget(self.attendance_card)
        main_layout.addLayout(cards_layout)
        chart_title = QLabel("Revenue Analytics")
        chart_title.setStyleSheet("""
        font-size:16px;
        font-weight:bold;
        margin-top:10px;""")
        main_layout.addWidget(chart_title)
        self.chart = RevenueChart()
        main_layout.addWidget(self.chart)

        # RECENT ADMISSIONS
        recent_label = QLabel("Recent Admissions")
        recent_label.setStyleSheet("font-size:16px;font-weight:bold;")
        main_layout.addWidget(recent_label)
        self.recent_list = QListWidget()
        main_layout.addWidget(self.recent_list)
        refresh_btn = QPushButton("Refresh Dashboard")
        refresh_btn.clicked.connect(self.load_dashboard)
        main_layout.addWidget(refresh_btn)

    def create_card(self, title, value):
        frame = QFrame()
        frame.setStyleSheet("""QFrame{
                border:1px solid #cccccc;
                border-radius:10px;
                padding:10px;}""")
        layout = QVBoxLayout(frame)
        title_label = QLabel(title)
        value_label = QLabel(value)
        value_label.setStyleSheet("""font-size:24px; font-weight:bold;""")
        layout.addWidget(title_label)
        layout.addWidget(value_label)
        frame.value_label = value_label
        return frame

    def load_dashboard(self):
        students = get_all_students()
        total_students = (get_total_students())
        total_revenue = (get_total_revenue())
        pending_fees = (get_pending_fees())
        today_attendance = (get_today_attendance())
        average_fee = 0
        if total_students:
            fee_total = 0
            for student in students:
                try:
                    fee_total += float(student.get("total_fee",0))
                except:
                    pass
            average_fee = (fee_total /total_students)
        self.students_card.value_label.setText(str(total_students))
        self.revenue_card.value_label.setText(f"₹{total_revenue:,.0f}")
        self.average_fee_card.value_label.setText(f"₹{average_fee:,.0f}")
        self.pending_card.value_label.setText(f"₹{pending_fees:,.0f}")
        self.attendance_card.value_label.setText(str(today_attendance))
        self.recent_list.clear()
        recent_students = students[-10:]
        recent_students.reverse()
        for student in recent_students:
            self.recent_list.addItem(
                f"{student.get('id', '')} | "
                f"{student.get('name', '')} | "
                f"{student.get('course', '')}")