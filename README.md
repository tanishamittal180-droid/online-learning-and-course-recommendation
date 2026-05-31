# online-learning-and-course-recommendation
# 🎓 Online Learning and Course Recommendation System

## 📌 Project Overview

The Online Learning and Course Recommendation System is a web-based platform designed to help learners discover, enroll in, and track online courses based on their interests, skills, and learning goals.

The system provides personalized course recommendations by analyzing user preferences, selected domains, and learning history. It aims to simplify the process of finding relevant educational content and improve the overall learning experience.
## 🚀 Features

### User Features

* User Registration and Login
* User Profile Management
* Browse Available Courses
* Search Courses by Category
* Personalized Course Recommendations
* Course Details and Descriptions
* Track Learning Progress
* Bookmark Favorite Courses
* Dashboard with Learning Statistics

### Admin Features

* Add New Courses
* Update Course Information
* Delete Courses
* Manage Users
* View Platform Analytics
## 🛠️ Technology Stack

### Frontend

* HTML5
* CSS3
* JavaScript
* Streamlit (for Python-based UI)

### Backend

* Python

### Database

* SQLite

### Libraries

* Pandas
* NumPy
* Streamlit
* Scikit-learn (for recommendations)

---

## 🏗️ System Architecture

User Interface
↓
Application Logic
↓
Recommendation Engine
↓
SQLite Database

### Modules

1. Authentication Module
2. Course Management Module
3. Recommendation Engine
4. User Dashboard
5. Progress Tracking Module

## 📂 Project Structure

Online-Learning-Recommendation-System/

├── app.py

├── database.py

├── recommendation.py

├── courses.csv

├── assets/

│ └── style.css

├── images/

│ ├── banner.jpg

│ ├── python.jpg

│ ├── ai.jpg

│ └── webdev.jpg

├── database.db

├── requirements.txt

└── README.md

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/online-learning-recommendation-system.git
cd online-learning-recommendation-system
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run app.py
```
## 💻 Expected Output

### Home Page

* Learning Platform Overview
* Featured Courses
* Popular Categories

### Dashboard

* User Information
* Recommended Courses
* Learning Progress

### Recommendation Page

* Skill-Based Recommendations
* Personalized Suggestions
## 🗄️ Database Tables

### Users

| Field    | Type    |
| -------- | ------- |
| id       | INTEGER |
| username | TEXT    |
| email    | TEXT    |
| password | TEXT    |

### Courses

| Field      | Type    |
| ---------- | ------- |
| id         | INTEGER |
| title      | TEXT    |
| category   | TEXT    |
| instructor | TEXT    |
| duration   | TEXT    |

### Enrollments

| Field     | Type    |
| --------- | ------- |
| id        | INTEGER |
| user_id   | INTEGER |
| course_id | INTEGER |
| progress  | INTEGER |

## 🎯 Recommendation Logic
The recommendation engine suggests courses based on:
* User Interests
* Selected Categories
* Previously Enrolled Courses
* Learning History
* Skill Preferences
Algorithms Used:
* Content-Based Filtering
* Similarity Matching
* Keyword Analysis
## 📸 Screenshots

### Home Page
<img width="1362" height="687" alt="Screenshot 2026-05-30 232726" src="https://github.com/user-attachments/assets/a42a4cbd-eac3-4b4d-abc5-b96a2f8831ad" />
<img width="1366" height="682" alt="Screenshot 2026-05-30 232949" src="https://github.com/user-attachments/assets/98b584e4-5fb1-4d54-9457-45fa813c6752" />

* Platform Landing Page

### Login Page
* User Authentication
  <img width="1366" height="660" alt="Screenshot 2026-05-30 233109" src="https://github.com/user-attachments/assets/a9a3b2be-13fe-4c09-a555-d8343f655b56" />

### Dashboard
* Personalized Learning Dashboard
<img width="1366" height="687" alt="Screenshot 2026-05-30 233138" src="https://github.com/user-attachments/assets/940a49be-37a5-491c-98d7-62e37a9af213" />

### Recommendation Section
* Recommended Courses List
<img width="1366" height="681" alt="Screenshot 2026-05-30 233011" src="https://github.com/user-attachments/assets/9a685348-db14-44db-82e2-d235fad1ac81" />

### Admin Panel
* Course Management Interface
<img width="1362" height="674" alt="Screenshot 2026-05-30 232753" src="https://github.com/user-attachments/assets/9f060030-3b5c-49dc-873d-5958139f90d0" />

## 🔒 Security Features
* User Authentication
* Session Management
* Input Validation
* SQL Injection Prevention
## 📈 Future Enhancements
* AI-Based Recommendations
* Certificate Generation
* Video Course Integration
* Quiz and Assessment Module
* Learning Analytics Dashboard
* Chatbot Support
* Mobile Application
## 🎓 Learning Outcomes
This project demonstrates:
* Full Stack Development
* Database Management
* Recommendation Systems
* User Authentication
* CRUD Operations
* Streamlit Application Development
* GitHub Project Management
## 👨‍💻 Author
Developed as a Full Stack Development and Machine Learning academic project.
## 📜 License

This project is intended for educational and learning purposes.
