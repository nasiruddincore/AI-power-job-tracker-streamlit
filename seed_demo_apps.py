from datetime import datetime, timedelta
from app.db import Application, SessionLocal, Task, User, init_db

init_db()

SAMPLE_APPLICATIONS = [
    {
        "company_name": "Stripe",
        "role_title": "Backend Software Engineer",
        "location": "Bengaluru / Hybrid",
        "source": "LinkedIn",
        "url": "https://stripe.com/jobs",
        "salary_note": "28–34 LPA",
        "stage": "TECH",
        "status_note": "Cleared recruiter screen; system design & API round scheduled.",
        "jd_text": (
            "Looking for a Backend Software Engineer strong in Python, SQL, PostgreSQL, "
            "REST APIs, Docker, and distributed systems."
        ),
        "skills_csv": "python,sql,postgresql,rest,docker",
        "task_title": "System design & payment idempotency prep",
        "task_days": 2,
    },
    {
        "company_name": "Linear",
        "role_title": "Full-Stack Product Engineer",
        "location": "Remote",
        "source": "Referral",
        "url": "https://linear.app/careers",
        "salary_note": "$145k–$170k",
        "stage": "SCREEN",
        "status_note": "Intro call completed with engineering lead.",
        "jd_text": (
            "Build fast workflows using TypeScript, React, Next.js, Node.js, and SQL."
        ),
        "skills_csv": "typescript,react,nextjs,node,sql",
        "task_title": "Send portfolio & architecture notes to hiring manager",
        "task_days": 1,
    },
    {
        "company_name": "Datadog",
        "role_title": "Python Observability Engineer",
        "location": "Remote",
        "source": "Company Portal",
        "url": "https://careers.datadoghq.com",
        "salary_note": "24–30 LPA",
        "stage": "OA",
        "status_note": "Online assessment link received; 5 days remaining.",
        "jd_text": (
            "Strong Python, SQL, Redis, Docker, and Kubernetes experience required."
        ),
        "skills_csv": "python,sql,redis,docker,kubernetes",
        "task_title": "Complete Datadog coding & debugging OA",
        "task_days": 4,
    },
    {
        "company_name": "Vercel",
        "role_title": "Frontend Infrastructure Engineer",
        "location": "Remote",
        "source": "LinkedIn",
        "url": "https://vercel.com/careers",
        "salary_note": "$150k",
        "stage": "HM",
        "status_note": "Hiring manager conversation lined up.",
        "jd_text": (
            "Work on React, Next.js, TypeScript, Git, and performance tooling."
        ),
        "skills_csv": "react,nextjs,typescript,git",
        "task_title": "Prepare past performance optimization examples",
        "task_days": 3,
    },
    {
        "company_name": "Notion",
        "role_title": "Data & Workflow Systems Engineer",
        "location": "Remote",
        "source": "Referral",
        "url": "https://www.notion.so/careers",
        "salary_note": "32 LPA",
        "stage": "OFFER",
        "status_note": "Verbal offer extended; reviewing compensation & equity details.",
        "jd_text": (
            "Python, SQL, PostgreSQL, REST, and data pipeline reliability."
        ),
        "skills_csv": "python,sql,postgresql,rest",
        "task_title": "Review offer breakdown and negotiate start date",
        "task_days": 5,
    },
    {
        "company_name": "Cloudflare",
        "role_title": "Systems & Edge Engineer",
        "location": "Remote",
        "source": "Job Board",
        "url": "https://www.cloudflare.com/careers",
        "salary_note": "22 LPA",
        "stage": "APPLIED",
        "status_note": "Application submitted via careers page.",
        "jd_text": "Python, Docker, Git, AWS, and API networking fundamentals.",
        "skills_csv": "python,docker,git,aws",
        "task_title": "Follow up with recruiter after 7 days",
        "task_days": 7,
    },
    {
        "company_name": "Supabase",
        "role_title": "Developer Experience Engineer",
        "location": "Remote",
        "source": "GitHub / Community",
        "url": "https://supabase.com/careers",
        "salary_note": "N/A",
        "stage": "SAVED",
        "status_note": "Bookmarked role; tailor resume before applying.",
        "jd_text": "PostgreSQL, SQL, TypeScript, React, and developer docs.",
        "skills_csv": "postgresql,sql,typescript,react",
        "task_title": "Tailor resume and apply before Friday",
        "task_days": 2,
    },
    {
        "company_name": "Acme FinTech",
        "role_title": "Backend Python Developer",
        "location": "Gurugram",
        "source": "LinkedIn",
        "url": "https://example.com/acme",
        "salary_note": "16 LPA",
        "stage": "REJECT",
        "status_note": "Not moving forward after round 1.",
        "jd_text": "Python, FastAPI, SQL, Docker.",
        "skills_csv": "python,fastapi,sql,docker",
        "task_title": "Log interview feedback & weak topics",
        "task_days": 1,
    },
]


def seed_for_email(target_email: str = "aarav.sharma@example.com") -> None:
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.email == target_email.strip().lower()).first()
        if not user:
            user = db.query(User).order_by(User.id.asc()).first()
        if not user:
            print("No user found in database. Create an account first.")
            return

        existing_titles = {
            (a.company_name, a.role_title)
            for a in db.query(Application).filter(Application.user_id == user.id).all()
        }

        added = 0
        for item in SAMPLE_APPLICATIONS:
            key = (item["company_name"], item["role_title"])
            if key in existing_titles:
                continue

            app_row = Application(
                user_id=user.id,
                company_name=item["company_name"],
                role_title=item["role_title"],
                location=item["location"],
                source=item["source"],
                url=item["url"],
                salary_note=item["salary_note"],
                stage=item["stage"],
                status_note=item["status_note"],
                jd_text=item["jd_text"],
                skills_csv=item["skills_csv"],
                notes_text=item["status_note"],
            )
            db.add(app_row)
            db.flush()

            db.add(
                Task(
                    application_id=app_row.id,
                    title=item["task_title"],
                    due_at=datetime.utcnow() + timedelta(days=item["task_days"]),
                    done=False,
                )
            )
            added += 1

        db.commit()
        print(f"Seeded {added} application(s) for {user.email}.")
    finally:
        db.close()


if __name__ == "__main__":
    seed_for_email()