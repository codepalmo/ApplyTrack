from datetime import date, timedelta
from flask import Flask, render_template, request, redirect, url_for, abort, Response
import sqlite3
import csv

app = Flask(__name__)


# Database connection
def get_db_connection():
    conn = sqlite3.connect("applications.db")
    conn.row_factory = sqlite3.Row
    return conn


# Create database table
def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            date_applied TEXT NOT NULL,
            status TEXT NOT NULL,
            notes TEXT
        )
    """)

    # Check existing application columns
    columns = [
        row["name"]
        for row in conn.execute(
            "PRAGMA table_info(applications)"
        ).fetchall()
    ]

    # Add interview_date if it does not exist
    if "interview_date" not in columns:
        conn.execute("""
            ALTER TABLE applications
            ADD COLUMN interview_date TEXT
        """)

    # Create Saved Jobs table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS saved_jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            job_link TEXT,
            deadline TEXT,
            notes TEXT,
            date_saved TEXT DEFAULT CURRENT_DATE
        )
    """)

    conn.commit()
    conn.close()


# Saved Jobs Page

@app.route("/saved-jobs")
def saved_jobs():
    conn = get_db_connection()

    search_query = request.args.get("search", "").strip()
    deadline_status = request.args.get("deadline_status", "").strip()

    today = date.today().isoformat()

    # Total saved jobs (independent of filters)
    total_saved = conn.execute(
        "SELECT COUNT(*) FROM saved_jobs"
    ).fetchone()[0]

    # Fetch jobs
    query = "SELECT * FROM saved_jobs WHERE 1=1"
    params = []

    # Search by company or role
    if search_query:
        query += " AND (company LIKE ? OR role LIKE ?)"
        params.extend([
            f"%{search_query}%",
            f"%{search_query}%"
        ])

    query += " ORDER BY date_saved DESC"

    jobs = conn.execute(query, params).fetchall()

    conn.close()

    # Filter by deadline status
    if deadline_status == "upcoming":
        jobs = [
            job for job in jobs
            if job["deadline"] and job["deadline"] > today
        ]

    elif deadline_status == "expired":
        jobs = [
            job for job in jobs
            if job["deadline"] and job["deadline"] < today
        ]

    elif deadline_status == "today":
        jobs = [
            job for job in jobs
            if job["deadline"] == today
        ]

    elif deadline_status == "no_deadline":
        jobs = [
            job for job in jobs
            if not job["deadline"]
        ]

    return render_template(
        "saved_jobs.html",
        jobs=jobs,
        total_saved=total_saved,
        today=today,
        search_query=search_query,
        deadline_status=deadline_status
    )

# Add a Saved Job

@app.route("/add-saved-job", methods=["GET", "POST"])
def add_saved_job():

    if request.method == "POST":

        company = request.form.get("company", "").strip()
        role = request.form.get("role", "").strip()
        job_link = request.form.get("job_link", "").strip()
        deadline = request.form.get("deadline", "").strip()
        notes = request.form.get("notes", "").strip()

        if not company or not role:
            return "Company and Role are required!", 400

        conn = get_db_connection()

        conn.execute("""
            INSERT INTO saved_jobs
            (company, role, job_link, deadline, notes)
            VALUES (?, ?, ?, ?, ?)
        """, (company, role, job_link, deadline, notes))

        conn.commit()
        conn.close()

        return redirect(url_for("saved_jobs"))

    return render_template("add_saved_job.html")


# Delete a Saved Job

# Edit a Saved Job

@app.route("/edit-saved-job/<int:id>", methods=["GET", "POST"])
def edit_saved_job(id):

    conn = get_db_connection()

    job = conn.execute(
        "SELECT * FROM saved_jobs WHERE id = ?",
        (id,)
    ).fetchone()

    if job is None:
        conn.close()
        return "Saved job not found!", 404

    if request.method == "POST":

        company = request.form.get("company", "").strip()
        role = request.form.get("role", "").strip()
        job_link = request.form.get("job_link", "").strip()
        deadline = request.form.get("deadline", "").strip()
        notes = request.form.get("notes", "").strip()

        if not company or not role:
            conn.close()
            return "Company and Role are required!", 400

        conn.execute("""
            UPDATE saved_jobs
            SET company = ?,
                role = ?,
                job_link = ?,
                deadline = ?,
                notes = ?
            WHERE id = ?
        """, (company, role, job_link, deadline, notes, id))

        conn.commit()
        conn.close()

        return redirect(url_for("saved_jobs"))

    conn.close()

    return render_template(
        "edit_saved_job.html",
        job=job
    )

@app.route("/delete-saved-job/<int:id>", methods=["POST"])
def delete_saved_job(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM saved_jobs WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("saved_jobs"))

# Dashboard

@app.route("/")
def home():
    conn = get_db_connection()

    search_query = request.args.get("search", "").strip()
    selected_status = request.args.get("status", "").strip()
    sort_order = request.args.get("sort", "newest")

    query = "SELECT * FROM applications WHERE 1=1"
    params = []

    if search_query:
        query += " AND (company LIKE ? OR role LIKE ?)"
        params.extend([
            f"%{search_query}%",
            f"%{search_query}%"
        ])

    if selected_status:
        query += " AND status = ?"
        params.append(selected_status)

    if sort_order == "oldest":
        query += " ORDER BY date_applied ASC, id ASC"
    else:
        query += " ORDER BY date_applied DESC, id DESC"

    applications = conn.execute(query, params).fetchall()

    # Calculate statistics using all applications
    all_applications = conn.execute(
        "SELECT * FROM applications"
    ).fetchall()
    
    upcoming_interviews = conn.execute("""
    SELECT *,
    CAST(
        julianday(interview_date) - julianday(date('now'))
        AS INTEGER
    ) AS days_until
    FROM applications
    WHERE interview_date IS NOT NULL
    AND interview_date >= date('now')
    ORDER BY interview_date ASC
""").fetchall()
        # Upcoming job application deadlines (next 7 days)
    today = date.today()
    next_week = today + timedelta(days=7)

    upcoming_deadlines = conn.execute("""
    SELECT *,
    CAST(
        julianday(deadline) - julianday(date('now'))
        AS INTEGER
    ) AS days_until
    FROM saved_jobs
    WHERE deadline IS NOT NULL
    AND deadline != ''
    AND deadline >= ?
    AND deadline <= ?
    ORDER BY deadline ASC
""", (
    today.isoformat(),
    next_week.isoformat()
)).fetchall()

    total = len(all_applications)

    shortlisted = sum(
        a["status"] == "Shortlisted"
        for a in all_applications
    )

    interviews = sum(
        a["status"] == "Interview"
        for a in all_applications
    )

    selected = sum(
        a["status"] == "Selected"
        for a in all_applications
    )
    status_counts = {
    "Applied": sum(a["status"] == "Applied" for a in all_applications),
    "Shortlisted": shortlisted,
    "Interview": interviews,
    "Selected": selected,
    "Rejected": sum(a["status"] == "Rejected" for a in all_applications)
    }

    conn.close()

    return render_template(
        "index.html",
        applications=applications,
        total=total,
        shortlisted=shortlisted,
        interviews=interviews,
        selected=selected,
        search_query=search_query,
        selected_status=selected_status,
        sort_order=sort_order,
        status_counts=status_counts,
        upcoming_interviews=upcoming_interviews,
        upcoming_deadlines=upcoming_deadlines,
    )


# Add application
@app.route("/add", methods=["GET", "POST"])
def add_application():
    if request.method == "POST":
        company = request.form["company"].strip()
        role = request.form["role"].strip()
        date_applied = request.form["date_applied"]
        status = request.form["status"]
        notes = request.form.get("notes", "").strip()
        interview_date = request.form.get("interview_date") or None

        if not company or not role or not date_applied:
            return "Please fill all required fields.", 400

        conn = get_db_connection()

        conn.execute("""
            INSERT INTO applications
            (company, role, date_applied, status, notes, interview_date)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            company, role, date_applied,
            status, notes, interview_date
        ))

        conn.commit()
        conn.close()

        return redirect(url_for("home"))

    return render_template("add_application.html")

# Edit application

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_application(id):
    conn = get_db_connection()

    application = conn.execute(
        "SELECT * FROM applications WHERE id = ?", (id,)
    ).fetchone()

    if application is None:
        conn.close()
        abort(404)

    if request.method == "POST":
        company = request.form["company"].strip()
        role = request.form["role"].strip()
        date_applied = request.form["date_applied"]
        status = request.form["status"]
        notes = request.form.get("notes", "").strip()
        interview_date = request.form.get("interview_date") or None

        if not company or not role or not date_applied:
            conn.close()
            return "Please fill all required fields.", 400

        conn.execute("""
            UPDATE applications
            SET company = ?, role = ?, date_applied = ?,
                status = ?, notes = ?, interview_date = ?
            WHERE id = ?
        """, (
            company, role, date_applied,
            status, notes, interview_date, id
        ))

        conn.commit()
        conn.close()

        return redirect(url_for("home"))

    conn.close()

    return render_template(
        "edit_application.html",
        application=application
    )

# Update application status
@app.route("/update_status/<int:id>", methods=["POST"])
def update_status(id):
    status = request.form["status"]

    allowed_statuses = [
        "Applied",
        "Shortlisted",
        "Interview",
        "Selected",
        "Rejected"
    ]

    if status not in allowed_statuses:
        abort(400)

    conn = get_db_connection()

    conn.execute(
        "UPDATE applications SET status = ? WHERE id = ?",
        (status, id)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home"))

# Export applications to CSV
@app.route("/export")
def export_applications():
    conn = get_db_connection()

    applications = conn.execute(
        "SELECT * FROM applications"
    ).fetchall()

    conn.close()

    output = []

    output.append([
        "Company",
        "Role",
        "Date Applied",
        "Status",
        "Interview Date",
        "Notes"
    ])

    for application in applications:
        output.append([
            application["company"],
            application["role"],
            application["date_applied"],
            application["status"],
            application["interview_date"],
            application["notes"]
        ])

    import io
    file = io.StringIO()
    writer = csv.writer(file)
    writer.writerows(output)

    return Response(
        file.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=ApplyTrack_Applications.csv"
        }
    )

# Delete application
@app.route("/delete/<int:id>", methods=["POST"])
def delete_application(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM applications WHERE id = ?", (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home"))


# Initialize database tables
create_table()


if __name__ == "__main__":
    app.run(debug=True)
