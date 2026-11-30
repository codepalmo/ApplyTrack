
# ApplyTrack – Job & Internship Application Tracker

ApplyTrack is a web-based application that helps students and job seekers organize and track their job and internship applications in one place.

It provides a simple dashboard to manage applications, monitor progress, save interesting job opportunities, and keep track of upcoming interviews and application deadlines.

## Features

- **Dashboard:** View application statistics and track overall progress.
- **Application Management:** Add, edit, delete, and manage job or internship applications.
- **Search & Filter:** Search applications by company or role and filter by application status.
- **Application Status Tracking:** Track statuses such as Applied, Shortlisted, Interview, and Selected.
- **Interview Tracking:** Keep track of upcoming interviews with countdowns.
- **Saved Jobs:** Save interesting job opportunities for later.
- **Deadline Tracking:** Monitor upcoming job application deadlines.
- **Analytics:** Visualize application statistics through charts.
- **CSV Export:** Export application records as a CSV file.
- **Responsive Design:** Access the application on desktop and mobile devices.

## Tech Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Flask
- **Database:** SQLite
- **Charts:** Chart.js
- **Version Control:** Git & GitHub

## Project Structure

```text
ApplyTrack/
│
├── app.py
├── applications.db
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

- User authentication
- Cloud database integration
- Email notifications for upcoming deadlines
- Advanced application analytics

## Author

**Chhering Palmo**

B.Tech Computer Science Engineering Student

[GitHub Profile](https://github.com/codepalmo)
