# 📖 Django Guestbook

A modern, lightweight web application built with Django that allows visitors to leave messages and view entries from others. 

![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![GitHub](https://img.shields.io/badge/github-%23121011.svg?style=for-the-badge&logo=github&logoColor=white)

## 📑 Table of Contents
- [Features](#-features)
- [Prerequisites](#-prerequisites)
- [Installation & Setup](#-installation--setup)
- [Running the Application](#-running-the-application)
- [Project Structure](#-project-structure)
- [Contributing](#-contributing)
- [License](#-license)

---
### Project Structure

```text
Django_Projects/
│
├── venvs/                  # Centralized folder for all virtual environments
│   └── guestbook-env/      # The specific environment for this project
│
└── guestbook_project/      # Main project root
    ├── guestbook/          # Django App (Models, Views, Templates)
    ├── guestbook_project/  # Project Settings (settings.py, urls.py)
    ├── .gitignore          # Git ignore file
    ├── db.sqlite3          # SQLite Database
    ├── manage.py           # Django management script
    └── requirements.txt    # Python dependencies
```
![Guestbook Homepage](screenshots/Django_GeustBook_Projec.png)

![Guestbook Homepage](screenshots/Django_GeustBook_Project_Entries.png)
...
## ✨ Features
- **Create Entries:** Visitors can sign the guestbook with their name and a message.
- **View Entries:** A clean, responsive interface to read all previous messages.
- **Admin Panel:** Built-in Django admin interface to moderate and manage guestbook entries.
- **SQLite Database:** Ready to use out of the box without complex database setup.

---

## ⚙️ Prerequisites
Before you begin, ensure you have the following installed on your machine:
- [Python 3.8+](https://www.python.org/downloads/)
- [Git](https://git-scm.com/)
- A terminal (PowerShell, Command Prompt, or Git Bash)

---

## 🚀 Installation & Setup

This project uses a centralised virtual environment folder (`venvs`) located one directory above the project root for better organisation. 

**1. Clone the repository:**
```bash
git clone https://github.com/bmunyiri/Django_GuestBook.git
cd guestbook_project

