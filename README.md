# 🎓 Academy CRM Management System
A desktop-based **Academy CRM Management System** developed using **Python** and **PySide6** to simplify the management of students, admissions, fees, attendance, and user accounts.

This application provides a clean and user-friendly interface for educational institutes to manage daily administrative tasks efficiently.

---

## 🚀 Features

* 🔐 Secure Login Authentication (bcrypt password hashing)
* 👥 Role-Based Access

  * Super Admin
  * Admin
  * Teacher
* 📊 Dashboard with statistics and charts
* 🎓 Student Admission Management
* 💰 Fee Collection & Payment Records
* 📅 Attendance Management
* 👤 User Management
* ⚙️ Academy Settings
* 🌙 Light/Dark Theme Support
* 📁 Local JSON Database Storage
* 🖥️ Desktop Application built with PySide6

---

## 🛠️ Tech Stack

| Technology   | Purpose              |
| ------------ | -------------------- |
| Python 3     | Programming Language |
| PySide6 (Qt) | Desktop GUI          |
| JSON         | Data Storage         |
| bcrypt       | Password Security    |
| Matplotlib   | Dashboard Charts     |
| Git          | Version Control      |
| GitHub       | Source Code Hosting  |

---

## 📂 Project Structure

```text
academy-crm-management/
│
├── api/
│   ├── api_methods.py
│   └── file_handler.py
│
├── config/
│   └── paths.py
│
├── data/
│   ├── users.json
│   ├── students.json
│   ├── fees.json
│   ├── attendance.json
│   └── settings.json
│
├── views/
│   ├── login_view.py
│   ├── dashboard_view.py
│   ├── admission_view.py
│   ├── fee_view.py
│   ├── attendance_view.py
│   ├── users_view.py
│   └── settings_view.py
│
├── uploads/
├── main.py
├── requirements.txt
└── README.md
```

---

## 📸 Screenshots

### Login Screen
<img width="452" height="382" alt="image" src="https://github.com/user-attachments/assets/21433c08-e445-4fab-a03f-2615ce555e3c" />


---

### Dashboard

<img width="1366" height="768" alt="image" src="https://github.com/user-attachments/assets/76de7492-8608-4a1a-8319-3c32e8f5cc86" />


---

### Student Admission


<img width="1366" height="768" alt="image" src="https://github.com/user-attachments/assets/4c0a0a23-aa75-489e-adf6-97e30eac4672" />

---

### Fee Collection

<img width="1366" height="768" alt="image" src="https://github.com/user-attachments/assets/2bd792c6-6ced-49cd-a961-02d51056e0b6" />


---

### Attendance Module
<img width="1366" height="768" alt="image" src="https://github.com/user-attachments/assets/3ef1fbe2-c484-42c1-8582-b18a9a3e23dc" />



---

### Settings

<img width="1366" height="768" alt="image" src="https://github.com/user-attachments/assets/ee17b5e4-72fa-4281-bb30-ba7d0a2c431f" />


---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/academy-crm-management.git
```

Move into the project folder:

```bash
cd academy-crm-management
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it.

**Windows**

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

---

## 📋 Modules

* Login Authentication
* Dashboard
* User Management
* Student Admission
* Fee Collection
* Attendance Management
* Academy Settings

---

## 🔒 Authentication

Passwords are securely stored using **bcrypt hashing**.

Different user roles have different permissions to ensure secure access to application features.

---

## 📈 Future Improvements

* SQLite/MySQL database support
* Report generation (PDF/Excel)
* Student ID card generation
* Email notifications
* Backup & Restore
* Search and advanced filtering
* Cloud database integration

---

## 👨‍💻 Author

**Anshul Bisht**

GitHub: https://github.com/codebisht

---

## 📄 License

This project is for learning and portfolio purposes.
