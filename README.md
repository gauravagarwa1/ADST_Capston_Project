# ADST Capstone — Project Phoenix

This repository contains the Project Phoenix capstone application in `phoenix_v6/`, alongside the project report, cleaned dataset, application database, and Power BI report export.

## Project Phoenix

A Flask + SQLite student learning and analytics workspace with student/teacher workflows, assignments and evaluation, notifications, career guidance, gamification, and multi-dataset analytics.

- **Application source:** [`phoenix_v6/`](phoenix_v6/)
- **Application documentation:** [`phoenix_v6/README.md`](phoenix_v6/README.md)
- **Project report:** [ADST REPORT.pdf](phoenix_v6/ADST%20REPORT.pdf)
- **Power BI report export:** [Project_Phoenix_PowerBI_Report.pdf](phoenix_v6/uploads/reports/Project_Phoenix_PowerBI_Report.pdf)

## Dashboard preview

![Project Phoenix teacher analytics dashboard preview](docs/screenshots/01-teacher-analytics-preview.jpg)

This image is a static visual preview of the teacher analytics dashboard layout, based on the project’s preview/design structure. The chart values are illustrative; this is **not** a screenshot of a live SQLite session or live student records.

## Run the application

See the [Phoenix V9 README](phoenix_v6/README.md) for requirements, setup instructions, and local run commands.

## Repository layout

```text
.
├── docs/screenshots/           # Project UI preview captures
├── phoenix_v6/
│   ├── app.py                  # Flask application
│   ├── data/                   # Local SQLite database and project data
│   ├── static/                 # CSS and JavaScript assets
│   ├── templates/              # Flask page templates
│   └── README.md               # Application setup and feature guide
└── README.md
```
