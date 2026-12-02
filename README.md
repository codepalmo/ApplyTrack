# ApplyTrack – Job & Internship Application Tracker

ApplyTrack is a web-based application designed to help students and job seekers manage their job and internship applications in one place. It provides an organized dashboard to track application progress, save job opportunities, monitor upcoming interviews, and stay updated on application deadlines.

## Live Demo

[Open ApplyTrack](https://applytrack-bno1.onrender.com)

## Features

- **Dashboard:** View application statistics and overall progress.
- **Application Management:** Add, edit, delete, and manage job and internship applications.
- **Search & Filter:** Search applications by company or role and filter by application status.
- **Status Tracking:** Track applications through Applied, Shortlisted, Interview, Rejected, and Selected statuses.
- **Interview Tracking:** Monitor upcoming interviews with countdown reminders.
- **Saved Jobs:** Save interesting job opportunities for future reference.
- **Deadline Tracking:** Keep track of upcoming application deadlines.
- **Analytics:** Visualize application statistics using interactive charts.
- **CSV Export:** Export application records as a CSV file.
- **Responsive Design:** Use the application across desktop and mobile devices.

## Application Screenshots

### Dashboard
![ApplyTrack Dashboard](screenshots/dashboard.png)

### My Applications
![My Applications](screenshots/applications.png)

### Saved Jobs
![Saved Jobs](screenshots/saved_jobs.png)

## Tech Stack

| Category | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Database | SQLite |
| Data Visualization | Chart.js |
| Version Control | Git, GitHub |
| Deployment | Render |

## Project Structure

```text
ApplyTrack/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── static/
│   ├── style.css
│   └── script.js
│
└── templates/
    ├── index.html
    ├── add_application.html
    ├── edit_application.html
    ├── saved_jobs.html
    ├── add_saved_job.html
    └── edit_saved_job.html
```

The SQLite database is created automatically when the application runs.

## Installation & Setup

1. Clone the repository:

```bash
git clone https://github.com/codepalmo/ApplyTrack.git
```

2. Navigate to the project directory:

```bash
cd ApplyTrack
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
python app.py
```

7. Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## Future Improvements

- User authentication and individual user accounts
- Persistent cloud database integration
- Email notifications for upcoming interviews and deadlines
- Advanced application analytics

## Author

**Chhering Palmo**  
B.Tech Computer Science Engineering Student  
[GitHub Profile](https://github.com/codepalmo)
