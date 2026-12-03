# 📌 Job Application Tracker Portal — `(AI power+job-tracker-streamlit)`

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.40%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-D71F00?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlalchemy.org/)
[![SQLite](https://img.shields.io/badge/SQLite-Local%20DB-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Analytics-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Plotly](https://img.shields.io/badge/Plotly-Charts-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/)
[![PowerShell](https://img.shields.io/badge/Windows-PowerShell-5391FE?style=for-the-badge&logo=powershell&logoColor=white)](https://learn.microsoft.com/powershell/)

> 🚀 **AI power+job-tracker-streamlit** — A high-contrast, multi-color dark mode Streamlit + SQLite portal for zero-Docker local job application tracking, `.ics` calendar reminders, JD keyword matching, CSV/JD imports, and funnel analytics.

---

## ✨ Core Capabilities

* 🎯 **10-Stage Application Pipeline:** Track roles across `SAVED`, `APPLIED`, `OA`, `SCREEN`, `TECH`, `HM`, `OFFER`, `ACCEPTED`, `REJECT`, and `WITHDRAWN`.
* 🔐 **Authentication & Account Management:** Register accounts and sign in securely using salted PBKDF2-HMAC password hashing.
* ⚡ **Quick-Add JD Parser & CSV Bulk Import:** Parse pasted job descriptions to pre-fill role/company metadata or bulk-import applications from `.csv` files.
* 🧠 **JD Keyword Extractor & Resume Match Score:** Extract technical skills from job descriptions, compute a match score against your skills, and spot missing keywords.
* 📅 **Tasks, Notes, Docs, Contacts & `.ICS` Reminders:** Manage follow-up tasks, notes, resume/cover references, contacts, and downloadable RFC-5545 `.ics` calendar reminders.
* 📊 **Pipeline & Weekly Analytics:** Monitor total applications, response rate, offer rate, stage distributions, and weekly trends with Plotly charts.
* 🌈 **High-Contrast Multi-Color Dark Theme:** Styled with radial/linear gradients, dark frosted cards, and high-contrast typography across every view.

---

## 📁 Project Folder Structure

```text
job-tracker-streamlit/
├── .gitignore
├── README.md
├── requirements.txt
├── test_app.py
├── seed_demo_apps.py
├── seed_ananya.py
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── db.py
│   ├── auth.py
│   ├── nlp.py
│   ├── ics_export.py
│   ├── csv_import.py
│   ├── theme.py
│   └── views/
│       ├── __init__.py
│       ├── auth_view.py
│       ├── pipeline.py
│       ├── add_import.py
│       ├── jd_matcher.py
│       └── analytics.py
└── data/
    └── .gitkeep
💻 PowerShell Setup & Execution Commands1. Navigate to Project Folder & Activate Virtual EnvironmentPowerShellcd "F:\IIT DELHI-1\IIP Project- Fullstack development-2026\job-tracker-streamlit"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
2. Install Required LibrariesPowerShellpip install -r requirements.txt
3. Run Smoke Tests (Optional)PowerShellpython -m streamlit run test_app.py
4. Seed Sample Data (Optional)PowerShellpython seed_demo_apps.py
python seed_ananya.py
5. Run the Main Streamlit PortalPowerShellpython -m streamlit run app/main.py
(Note: Use python -m streamlit run app/main.py to avoid Windows Application Control blocks on .venv\Scripts\streamlit.exe.)🧩 Tech Stack SummaryComponentStickers & StackPurpose🖥️ Frontend & Theme + Custom Dark CSSMulti-view UI, forms, pipeline board & high-contrast dark theme🗄️ Database & ORM + Local persistent storage for users, applications, tasks & contacts🧠 JD Skill MatcherExtracts JD keywords & computes resume match score📅 Calendar ExportRFC-5545 .ICSGenerates downloadable calendar reminder files📈 Analytics & Charts + Calculates response/offer rates & renders funnel and weekly charts
