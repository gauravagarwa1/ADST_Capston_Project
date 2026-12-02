# Project Phoenix V9 — Purple Data & Learning Workspace

A Flask + SQLite prototype for student project management, teacher-led evaluation, career guidance, gamification, notifications and a multi-dataset analytics center.

## V9 highlights documented in the source

- Purple/lavender interface with white surfaces and responsive layouts.
- Teacher workflow: create an assignment, review submissions, publish a final grade and notify the student.
- Student workflow: assigned projects, drafts/submissions, preliminary AI feedback, teacher feedback, points and career guidance.
- Analytics: SQLite-backed charts and separate uploaded-dataset dashboards.
- Data Center: multiple uploaded CSV/XLS/XLSX/PDF/DOCX/PPTX/image/ZIP files.
- Dataset dashboards: charts, schema, data-quality summaries, a data explorer and CSV export.
- Notifications for assignments, submissions and published grades.
- Settings and Help pages, plus transitions and reduced-motion support.

## Run

```bash
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000`.

Demo accounts listed by the project:
- Student: `student@phoenix.local` / `student123`
- Teacher: `teacher@phoenix.local` / `teacher123`

## Browser screenshots

These images are real Chromium captures from the Flask V6 application using its local SQLite demo data.

![Phoenix V6 login](../docs/screenshots/01-phoenix-v6-login.png)

![Phoenix V6 teacher dashboard](../docs/screenshots/02-phoenix-v6-teacher-dashboard.png)

## Product rule

AI scores are preliminary. The teacher publishes the final grade. Uploaded datasets are separate analytical inputs and never overwrite the live Phoenix database.
