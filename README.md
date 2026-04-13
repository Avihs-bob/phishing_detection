📌 Phishing Detection & Awareness System (ML-Based)
🔍 Overview

This project is an Intelligent Phishing Detection and Simulation System that:

Detects phishing emails using Machine Learning
Simulates phishing attacks
Tracks user behavior
Provides analytics via a dashboard

Unlike traditional systems, it focuses on human behavior analysis + awareness training.

⚙️ Features

📧 Phishing email classification (ML)
🎯 Phishing simulation via email
🧠 User behavior tracking (click / submit / ignore)
📊 Admin dashboard with charts
🛡 Awareness feedback system

🧠 Machine Learning
TF-IDF Vectorization
Logistic Regression Classifier
Dataset: Custom phishing + legitimate emails
🛠 Tech Stack
Python (Flask)
HTML, CSS, JavaScript
SQLite
Scikit-learn
Chart.js

🚀 HOW TO RUN THIS PROJECT (STEP-BY-STEP)
🔹 Step 1: Clone Repository
git clone https://github.com/your-username/phishing-project.git
cd phishing-project
🔹 Step 2: Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # Windows
🔹 Step 3: Install Required Modules
pip install -r requirements.txt
🔹 Step 4: Create .env File

Create a file named .env in root:

EMAIL=your_email@gmail.com
APP_PASSWORD=your_app_password

⚠️ Use Gmail App Password (not real password)

🔹 Step 5: Train the ML Model
python train_model.py

This will generate:
phishing_model.pkl
vectorizer.pkl
🔹 Step 6: Run the Application
python login.py
🔹 Step 7: Open in Browser
http://127.0.0.1:5000/
🔹 Step 8: Access Dashboard
http://127.0.0.1:5000/admin
🔹 Step 9: Send Phishing Simulation Emails
python mail.py

📊 Dashboard Includes
Total emails sent
Click rate
Submission rate
User activity table
Behavior analysis (pie chart)
Engagement overview (bar chart)

📂 Project Structure
project/
│
├── templates/
├── static/
├── login.py
├── mail.py
├── train_model.py
├── README.md
├── requirements.txt
├── .gitignore

⚠️ Important Notes
.env is required for email functionality
Model files are generated after training
Database is created automatically

🚧 Limitations
Small dataset
Basic ML model
No real-time email scanning

🔮 Future Improvements
Deep learning models (BERT)
Real-time phishing detection
Risk scoring system
Bulk campaign simulation

👩‍💻 Authors
Princy

📌 License
For academic and educational use only.