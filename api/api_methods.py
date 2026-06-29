from pathlib import Path
import json, bcrypt, shutil
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
USERS_FILE = DATA_DIR / "users.json"
STUDENTS_FILE = DATA_DIR / "students.json"
FEES_FILE = DATA_DIR / "fees.json"
ATTENDANCE_FILE = DATA_DIR / "attendance.json"
SETTINGS_FILE = DATA_DIR / "settings.json"


def get_all_students():
    try:
        with open(STUDENTS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except Exception:
        return []

def get_student_by_id(student_id):
    students = get_all_students()
    for student in students:
        if student.get("id") == student_id:
            return student
    return None

def delete_student(student_id):
    students = get_all_students()
    students = [student for student in students if student.get("id") != student_id]
    save_json(STUDENTS_FILE,students)
    uploads_folder = (BASE_DIR / "uploads" / student_id)
    if uploads_folder.exists():
        shutil.rmtree(uploads_folder)
    return True

def create_student(data):
    students = get_all_students()
    new_id = f"STU_{len(students)+1:03d}"
    data["id"] = new_id
    students.append(data)
    with open(STUDENTS_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)
    return new_id

def generate_student_id():
    students = get_all_students()
    return f"STU_{len(students)+1:03d}"

def search_students(query):
    students = get_all_students()
    query = query.lower()
    return [student for student in students if query in str(student).lower()]

def update_student(student_id, updated_data):
    students = get_all_students()
    for i, student in enumerate(students):
        if student["id"] == student_id:
            students[i] = updated_data
            save_json(STUDENTS_FILE, students)
            return True
    return False

def get_fee_record(student_id):
    fees = load_json(FEES_FILE)
    return [fee for fee in fees if fee["student_id"] == student_id]

def record_payment(student_id, amount, mode, months):
    fees = load_json(FEES_FILE)
    student = get_student_by_id(student_id)
    transaction = {
        "student_id": student_id,
        "student_name":student["name"],
        "payment_date":datetime.now().strftime("%Y-%m-%d"),
        "amount_paid": amount,
        "payment_mode": mode,
        "months_covered": months,
        "status": "Paid"}
    fees.append(transaction)
    save_json(FEES_FILE, fees)
    return transaction

def get_fee_summary(student_id):
    student = get_student_by_id(student_id)
    if not student:
        return {}
    total_fee = float(student.get("total_fee",0))
    records = get_fee_record(student_id)
    paid = sum(float(r["amount_paid"]) for r in records)
    balance = total_fee - paid
    return {
        "total_fee": total_fee,
        "paid": paid,
        "balance": balance,
        "status":"Paid" if balance <= 0 else "Pending"}

def load_json(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except Exception:
        return []

def save_json(file_path, data):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

def authenticate_user(username, password):
    try:
        users = load_json(USERS_FILE)
        for user in users:
            if user.get("username", "") == username:
                if not user.get("active",True):
                    return None
                stored_hash = user.get("password_hash","")
                if not stored_hash:
                    return None
                if bcrypt.checkpw(password.encode(), stored_hash.encode()):
                    return user
        return None
    except Exception as e:
        print(f"Authentication Error: {e}")

def get_attendance():
    return load_json(ATTENDANCE_FILE)

def get_attendance_by_date(date):
    attendance = get_attendance()
    return [row for row in attendance if row["date"] == date]

def mark_attendance(student_id, student_name, course, batch, date,time, status):
    attendance = load_json(ATTENDANCE_FILE)
    for record in attendance:
        if (record["student_id"] == student_id and record["date"] == date):
            return False
    attendance.append({
        "student_id": student_id,
        "student_name": student_name,
        "course": course,
        "batch": batch,
        "date": date,
        "time": time,
        "status": status})
    save_json(ATTENDANCE_FILE,attendance)
    return True

def get_total_students():
    students = get_all_students()
    return len(students)

def get_total_revenue():
    fees = load_json(FEES_FILE)
    total = 0
    for fee in fees:
        try:
            total += float(fee.get("amount_paid",0))
        except:
            pass
    return total

def get_pending_fees():
    students = get_all_students()
    total_pending = 0
    for student in students:
        try:
            total_fee = float(student.get("total_fee",0))
            summary = get_fee_summary(student["id"])
            total_pending += float(summary.get("balance",0))

        except:
            pass
    return total_pending

def get_today_attendance():
    today = datetime.now().strftime("%Y-%m-%d")
    attendance = load_json(ATTENDANCE_FILE)
    return len([a for a in attendance if a["date"] == today])

def create_user(name, role, username, password):
    users = load_json(USERS_FILE)
    for user in users:
        if (user["username"]== username):
            return False
    password_hash = bcrypt.hashpw(password.encode(),bcrypt.gensalt()).decode()
    user = {
        "id": len(users) + 1,
        "name": name,
        "role": role,
        "username": username,
        "active": True,
        "password_hash": password_hash}
    users.append(user)
    save_json(USERS_FILE,users)
    return True

def create_student_with_id(student_data):
    students = get_all_students()
    student_id = f"STU_{len(students)+1:03d}"
    student_data["id"] = student_id
    students.append(student_data)
    save_json(STUDENTS_FILE,students)
    return student_id