# 🛡️ SQLGUARD – Smart SQL Injection Detection System

### Protecting web applications, one input at a time.

## 👋 About the Project

SQLGUARD is a web-based project developed to explore how machine learning can help identify SQL injection attacks and make web applications safer.

SQL injection is one of the common security threats faced by web applications. A simple input field can sometimes become a way for attackers to manipulate database queries.

That's where SQLGUARD comes in.

The system uses a **Convolutional Neural Network (CNN)** to analyse user inputs and identify patterns that may indicate a SQL injection attempt. The goal is to make detection easier while providing users with a simple interface to interact with the system.

## ✨ What Can SQLGUARD Do?

- **SQL Injection Detection:** Analyses submitted inputs to identify potentially malicious patterns.
- **CNN-Based Detection:** Uses a trained machine learning model to classify input patterns.
- **User-Friendly Interface:** Provides a simple web interface for users.
- **Admin Panel:** Includes an administrative panel to support communication between users and the administrator.
- **Contact Admin Support:** If users encounter a suspected SQL injection situation, they can contact the admin to report the issue or request assistance.
- **Database Integration:** Uses database support to manage application data.

## 🧑‍💻 Admin Support – You're Not Alone!

Security issues can be confusing, especially when users don't know what to do after encountering a suspicious activity.

That's why SQLGUARD includes an **Admin Support feature**.

Users who encounter a suspected SQL injection attack or have concerns about suspicious input can reach out to the administrator through the available contact/support facility.

The administrator can receive these concerns and communicate with users to provide assistance.

The idea is simple: detection is important, but having someone to contact when something goes wrong is important too.

## 🧠 Machine Learning Behind SQLGUARD

SQLGUARD uses a **Convolutional Neural Network (CNN)** to analyse input patterns.

The trained model and vectorizer are used as part of the detection process.

**Important model files:**
- `model_1.h5` – Trained CNN model.
- `vectorizer.joblib` – Used for text input vectorization.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Django | Web application framework |
| TensorFlow / Keras | CNN model |
| HTML & CSS | Frontend design |
| JavaScript | Frontend functionality |
| SQLite | Database |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
SQLGUARD/
│
├── sql_injection/
│   ├── ML/
│   │   ├── model_1.h5
│   │   ├── vectorizer.joblib
│   │   └── ...
│   ├── static/
│   ├── templates/
│   ├── manage.py
│   └── ...
│
├── .gitattributes
├── .gitignore
└── README.md
```

## ⚙️ How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Johnfywilfred/SQLGUARD.git
```

### 2. Navigate to the project directory

```bash
cd SQLGUARD/sql_injection
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the environment

```bash
source venv/bin/activate
```

### 5. Install the required packages

```bash
pip install -r requirements.txt
```

### 6. Apply database migrations

```bash
python3 manage.py migrate
```

### 7. Start the server

```bash
python3 manage.py runserver
```

Open your browser and visit:

`http://127.0.0.1:8000/`

*Note: The installation commands assume that a requirements.txt file is included in the project.*

## 🎯 Why I Built SQLGUARD

I wanted to explore how machine learning could be applied to a real-world cybersecurity problem.

SQLGUARD gave me an opportunity to work with Python, Django, machine learning, databases, and web development while understanding the importance of application security.

This project is a learning journey as much as it is a technical implementation, and there's always room to improve and add more features.

## 👨‍💻 Developed By

**Johnfy Wilfred**  
Data Scientist

GitHub: [@Johnfywilfred](https://github.com/Johnfywilfred)
- LinkedIn: [Connect with me](https://www.linkedin.com/in/johnfy-wilfred-07b877283?utm_source=share_via&utm_content=profile&utm_medium=member_android)
---

⭐ If you find SQLGUARD interesting, feel free to explore the project and give it a star!
