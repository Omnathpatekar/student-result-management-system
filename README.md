# Student Result Management System

## Project Description
A web-based Student Result Management System built with Python and Django. It allows
management of student records, subjects, and exam results, with automatic calculation
of total marks, percentage, and PASS/FAIL status.

## Features
- Add, view, search, edit, and delete students
- Add, view, edit, and delete subjects
- Record results linked to students and subjects, with duplicate prevention
- Automatic calculation of total marks, percentage, and PASS/FAIL status
- Search a student's result by Student ID
- Dashboard showing total students, subjects, results, and pass/fail counts
- Django Admin panel for managing all data

## Technologies Used
- Python
- Django
- Django Templates
- HTML & CSS
- SQLite

## Project Structure

student-result-management-system/
├── manage.py
├── student_result_management/
│ ├── settings.py
│ ├── urls.py
│ └── ...
├── results/
│ ├── models.py
│ ├── views.py
│ ├── forms.py
│ ├── urls.py
│ └── admin.py
├── templates/
│ ├── base.html
│ ├── home.html
│ ├── dashboard.html
│ ├── students/
│ ├── subjects/
│ └── results/
├── static/
│ └── css/style.css
├── requirements.txt
├── .gitignore
└── README.md


## Database
SQLite is used as the database. The system has three models:
- **Student** — stores student details
- **Subject** — stores subject details
- **Result** — links a Student and a Subject with marks obtained (ForeignKey relationships)

## Installation
```bash
git clone https://github.com/Omnathpatekar/student-result-management-system
cd student-result-management-system
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
```

## How to Run
```bash
python manage.py runserver
```
Visit `http://127.0.0.1:8000/`

## Screenshots
_Add screenshots here after testing the app._

## Future Improvements
- Add user authentication for students/staff
- Export results as PDF
- Add grade-based evaluation instead of only PASS/FAIL
- Deploy to a cloud platform

## Author
Omnath Bhagirath Patekar
