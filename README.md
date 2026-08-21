# TaskMaster Pro

A multilingual task-management web application built with **Python and Flask**. The project focuses on authentication, private task lists, task organization, and a responsive user interface available in English and German.

![TaskMaster Pro screenshot](screenshot.png)

## Highlights

- User registration and login with password hashing through Werkzeug.
- Private task lists with create, edit, complete, and delete actions.
- Priority levels, due dates, and a dashboard showing task statistics.
- English/German interface switching with session-based language preferences.
- Responsive layout for desktop, tablet, and mobile browsers.
- SQLite persistence with a simple relational data model.

## Technology stack

| Area | Technologies |
| --- | --- |
| Backend | Python 3, Flask |
| Database | SQLite |
| Frontend | HTML5, CSS3, JavaScript |
| Security | Werkzeug password hashing, Flask sessions |
| UI | CSS Grid, Flexbox, responsive design |

## Project structure

```text
TaskMaster-Pro/
├── app.py
├── templates/
│   ├── layout.html
│   ├── index.html
│   ├── login.html
│   └── register.html
├── static/
│   ├── style.css
│   └── script.js
├── screenshot.png
├── README.md
└── README_DE.md
```

## Run locally

### Prerequisites

- Python 3.9 or newer
- pip
- A modern web browser

### Installation

```bash
git clone https://github.com/codebyamine/TaskMaster-Pro.git
cd TaskMaster-Pro
python -m venv .venv

# macOS/Linux
source .venv/bin/activate

# Windows PowerShell
# .venv\Scripts\Activate.ps1

pip install Flask Werkzeug
python app.py
```

Open `http://127.0.0.1:5000` in your browser and create a local account. The SQLite database is created when the application starts.

## Learning objectives

This project was built to practise Flask routing, sessions, password hashing, SQLite persistence, server-rendered templates, form handling, responsive CSS, and client-side JavaScript. It also provided practical experience designing a bilingual user experience.

## Status

This is a learning and portfolio project. Future improvements could include automated tests, CSRF protection, production configuration, and deployment documentation.

## Author

**Amine Ghanjfa** — [GitHub](https://github.com/codebyamine) · [LinkedIn](https://www.linkedin.com/in/amine-ghanjfa-82a33833b/)
