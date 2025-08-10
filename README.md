Student Exam Portal
A full-stack exam-taking application where students can register, log in, take a timed multiple-choice exam, and view their scores. Built with React (frontend), Python Flask (backend), and MySQL (database).

Features
User registration & login with JWT authentication

Exam interface with MCQs, timer (30 mins), and navigation

Auto-submit on timer end

Result display after submission

Tech Stack
Frontend: React.js

Backend: Python Flask, Flask-JWT-Extended

Database: MySQL

API Testing: Postman

Setup Instructions
1. Clone the repository
bash
Copy
Edit
git clone https://github.com/Ashwitha313/student-exam-portal.git
cd student-exam-portal
2.Backend Setup
bash
Copy
Edit
cd server
pip install -r requirements.txt
mysql -u root -p < questions.sql
python app.py
3. Frontend Setup
bash
Copy
Edit
cd ../client
npm install
npm start
   4.Login/Register
Open the frontend in your browser (http://localhost:3000)

Register a new account, then log in

Start the exam

API Endpoints
POST /register → Register new user

POST /login → Login user, returns JWT token

GET /questions → Fetch exam questions

POST /submit → Submit answers and get score
