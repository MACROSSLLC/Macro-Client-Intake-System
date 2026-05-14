# 🥗 Macro Client Intake System

A clean, full-featured client intake management system built with **Python Flask** — designed for macro coaches, nutritionists, and personal trainers.

---

## ✨ Features

| Feature | Details |
|---------|---------|
| **Client Intake Form** | 7 sections: Personal · Physical · Goals · Activity · Diet · Health · Notes |
| **Dashboard** | Stats cards (Total / New / Active / Archived) + recent clients |
| **Client List** | Searchable, filterable by status, with BMI display |
| **Client Detail View** | Full profile with live BMI calculation & category |
| **CRUD** | Create · Read · Update · Delete with confirmation modal |
| **Status Management** | New → Active → On Hold → Archived |
| **Form Validation** | Client-side + server-side |
| **SQLite Database** | Zero-config, file-based via SQLAlchemy |

---

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the app
python app.py
# or
flask run

# 3. Open browser
http://localhost:5000
```

---

## 📁 Project Structure

```
macro-client-intake-system/
├── app.py                  # Flask app, models, routes
├── requirements.txt
├── instance/
│   └── clients.db          # SQLite database (auto-created)
├── templates/
│   ├── base.html           # Layout + navbar
│   ├── index.html          # Dashboard
│   ├── clients.html        # Client list
│   ├── view.html           # Client detail
│   └── form.html           # New/Edit form
└── static/
    ├── css/style.css
    └── js/app.js
```

---

## 📋 Intake Form Sections

1. **Personal Information** — name, email, phone, DOB, gender, occupation
2. **Physical Stats** — height, weight, body fat % → auto BMI calculation
3. **Goals** — primary/secondary goal, target weight, deadline, motivation
4. **Activity & Lifestyle** — activity level, exercise frequency & types, sleep, stress
5. **Diet & Nutrition** — diet type, meals/day, allergies, intolerances, favourite/disliked foods, supplements, water intake, budget, cooking skill
6. **Health Information** — medical conditions, medications, digestive issues
7. **Additional** — how they heard about you, extra notes

---

## 🛠 Tech Stack

- **Backend:** Python 3, Flask 3, SQLAlchemy 2
- **Database:** SQLite (auto-created on first run)
- **Frontend:** Bootstrap 5.3, Bootstrap Icons
- **No JavaScript framework** — server-rendered Jinja2 templates
