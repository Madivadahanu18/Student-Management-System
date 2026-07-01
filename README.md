# Student Management System (SMS) Portal

A production-ready, modular Model-View-Controller (MVC) Student Management System built using Python (Flask), SQLite, Vanilla CSS, JavaScript, and an embedded custom Machine Learning prediction engine.

## Features

1. **Authentication System**:
   - Secure login & registration for Admins, Faculty, and Students.
   - Role-Based Access Control (RBAC) via session decorators.
   - Simulated password recovery (dispatched via server stdout logs).
2. **Student Module**:
   - Dynamic profile editing, grades lookup, and cumulative GPA calculation.
   - Course-wise attendance progress bars.
   - Interactive coursework log & assignments viewer.
   - Live alerts inbox.
3. **Faculty Module**:
   - Roster manager to log class attendance (Present, Late, Absent).
   - Gradebooks manager to upload assignment marks with auto-calculated grades.
   - Homework publishers & course announcement broadcasters.
4. **Admin Module**:
   - CRUD management dashboard for Departments, Courses, Student/Faculty profiles.
   - Fee invoice collection, outstanding logs, and billing triggers.
   - Reset user credentials & general user account lists.
5. **AI Analytics & Predictions**:
   - Custom Linear Regression engine built from scratch in pure Python (no compiler binaries required).
   - Real-time final grade prediction, at-risk student flags, and personalized study suggestions based on current class standings.
6. **Report Generation**:
   - Official PDF Report Card exports powered by `reportlab`.
   - Multi-sheet Styled Excel sheets exports powered by `openpyxl`.

---

## Tech Stack
- **Backend**: Python 3.14+ (Flask)
- **Database**: SQLite (fully normalized schema with indexing)
- **Frontend**: HTML5, Vanilla CSS3 (Custom light/dark design system variables), JavaScript (Chart.js CDN)
- **ML Engine**: Pure Python Gradient Descent Linear Regression (zero compilation dependencies)

---

## Directory Structure
```text
student_management_system/
├── app.py                  # Core setup, routes registry, database trigger hook
├── requirements.txt        # Backend server, Excel, and PDF dependencies
├── README.md               # User manual
├── database/
│   ├── db.py               # Database connections and query helpers
│   ├── schema.sql          # DB tables declarations & constraints
│   └── seed.py             # Pre-loaded mock profiles, grades, and logs seeder
├── models/
│   ├── user.py             # User and profile models
│   └── academic.py         # Courses, marks, attendance, and fee models
├── routes/
│   ├── auth.py             # Authentication blueprints
│   ├── student.py          # Student views
│   ├── faculty.py          # Faculty operations
│   ├── admin.py            # Administrative panel
│   └── api.py              # AJAX chart data and AI endpoint queries
├── services/
│   ├── auth_service.py     # Auth, encryption, and password recovery logic
│   ├── student_service.py  # GPA, coursework, and notifications logic
│   ├── faculty_service.py  # Grading, attendance lists, and announcement services
│   ├── admin_service.py    # CRUD and analytics dashboard metrics
│   ├── ai_service.py       # Custom ML engine grades fitting and recommendations
│   └── report_service.py   # Styled PDF and Excel compiler exports
├── static/
│   ├── css/
│   │   └── styles.css      # Responsive palette styles, templates, themes
│   └── js/
│       ├── main.js         # Mobile sidebar toggles, theme settings, notifications
│       └── charts.js       # Telemetry loaders
├── templates/
│   ├── base.html           # Main layout scaffold
│   ├── login.html          # Dynamic login/forgot password panels
│   ├── register.html       # Role selection registrations
│   ├── student_dash.html   # Student dashboards views
│   ├── faculty_dash.html   # Faculty dashboards views
│   └── admin_dash.html     # Administrative dashboards views
└── utils/
    └── helpers.py          # Currency formatters & age calculator helpers
```

---

## Setup & Execution

### 1. Install Dependencies
Run from the root directory:
```bash
pip install -r requirements.txt
```

### 2. Start Application
Launch the Flask development server:
```bash
python app.py
```
Upon launching, Flask will automatically bootstrap the database file (`sms.db`) and seed the system with mock profiles, marks, and attendance logs.

### 3. Access Portal
Open your web browser and navigate to:
[http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## Pre-loaded Test Accounts
To review the various Role-Based dashboards, log in with the following credentials:

| Role | Username | Password |
| :--- | :--- | :--- |
| **Admin** | `admin@sms.edu` | `AdminPass123` |
| **Faculty** | `turing@sms.edu` | `FacultyPass123` |
| **Student** | `alice@sms.edu` | `StudentPass123` |
