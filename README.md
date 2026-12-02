# ADST Capstone — Project Phoenix

This repository contains the Project Phoenix capstone application in `phoenix_v6/`, alongside the project report, datasets, local database and Power BI report export.

## Project Phoenix

The application source is a Flask + SQLite student learning and analytics prototype with student/teacher workflows, assignments and evaluation, notifications, career guidance, gamification and multi-dataset analytics.

- **Application source:** [`phoenix_v6/`](phoenix_v6/)
- **Application documentation:** [`phoenix_v6/README.md`](phoenix_v6/README.md)
- **Project report:** [ADST REPORT.pdf](phoenix_v6/ADST%20REPORT.pdf)
- **Power BI report export:** [Project_Phoenix_PowerBI_Report.pdf](phoenix_v6/uploads/reports/Project_Phoenix_PowerBI_Report.pdf)

## Run the application

See the [Phoenix V9 README](phoenix_v6/README.md) for dependency installation, local configuration and run instructions.

## Screenshot status

The dashboard graphic previously shown here was a design preview with illustrative values, not a screenshot from the running Flask application. It has been removed from the screenshot gallery. A live application screenshot will be added only after the app is launched and its pages are verified against the local database.

## Repository layout

```text
.
├── phoenix_v6/
│   ├── app.py                  # Flask application
│   ├── data/                   # Local SQLite database and project data
│   ├── static/                 # CSS and JavaScript assets
│   ├── templates/              # Flask page templates
│   └── README.md               # Application setup and feature guide
└── README.md
```
