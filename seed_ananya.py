from datetime import datetime, timedelta
from app.db import Application, SessionLocal, Task, User, init_db

init_db()

ANANYA_APPS = [
    {
        "company_name": "Figma",
        "role_title": "Full-Stack & UI Engineer",
        "location": "Remote",
        "source": "Referral",
        "url": "https://www.figma.com/careers",
        "salary_note": "28 LPA",
        "stage": "TECH",
        "status_note": "Passed initial screen; technical round scheduled.",
        "jd_text": "React, TypeScript, Next.js, SQL, and interactive UI performance.",
        "skills_csv": "react,typescript,nextjs,sql",
        "task_title": "Prepare UI architecture & state management walkthrough",
        "task_days": 2,
    },
    {
        "company_name": "Atlassian",
        "role_title": "Full-Stack Software Engineer",
        "location": "Bengaluru",
        "source": "LinkedIn",
        "url": "https://www.atlassian.com/company/careers",
        "salary_note": "26 LPA",
        "stage": "SCREEN",
        "status_note": "Recruiter screen scheduled.",
        "jd_text": "TypeScript, React, Node.js, REST APIs, PostgreSQL, and Git.",
        "skills_csv": "typescript,react,node,rest,postgresql,git",
        "task_title": "Review Atlassian team match notes before recruiter call",
        "task_days": 1,
    },
    {
        "company_name": "Postman",
        "role_title": "Backend & API Engineer",
        "location": "Bengaluru",
        "source": "Company Portal",
        "url": "https://www.postman.com/company/careers",
        "salary_note": "24 LPA",
        "stage": "OA",
        "status_note": "Online assessment due soon.",
        "jd_text": "Python, Node.js, SQL, Redis, Docker, and REST APIs.",
        "skills_csv": "python,node,sql,redis,docker,rest",
        "task_title": "Complete Postman online coding assessment",
        "task_days": 3,
    },
    {
        "company_name": "Razorpay",
        "role_title": "Software Development Engineer II",
        "location": "Bengaluru / Hybrid",
        "source": "LinkedIn",
        "url": "https://razorpay.com/jobs",
        "salary_note": "25 LPA",
        "stage": "APPLIED",
        "status_note": "Application submitted.",
        "jd_text": "Python, SQL, PostgreSQL, Docker, AWS, and microservices.",
        "skills_csv": "python,sql,postgresql,docker,aws",
        "task_title": "Check application portal & send follow-up note",
        "task_days": 5,
    },
    {
        "company_name": "Shopify",
        "role_title": "Web Platform Developer",
        "location": "Remote",
        "source": "Job Board",
        "url": "https://www.shopify.com/careers",
        "salary_note": "$135k",
        "stage": "SAVED",
        "status_note": "Bookmarked for resume tailoring.",
        "jd_text": "React, TypeScript, SQL, GraphQL, and Git.",
        "skills_csv": "react,typescript,sql,graphql,git",
        "task_title": "Tailor resume and submit application",
        "task_days": 2,
    },
    {
        "company_name": "HubSpot",
        "role_title": "Software Engineer, CRM Platform",
        "location": "Remote",
        "source": "Referral",
        "url": "https://www.hubspot.com/careers",
        "salary_note": "23 LPA",
        "stage": "HM",
        "status_note": "Hiring manager round lined up.",
        "jd_text": "Python, SQL, REST APIs, Docker, and data structures.",
        "skills_csv": "python,sql,rest,docker,dsa",
        "task_title": "Prepare cross-functional collaboration stories for HM",
        "task_days": 4,
    },
]


def main() -> None:
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.email == "ananya.verma@example.com").first()
        if not user:
            print("User ananya.verma@example.com not found. Create the account first.")
            return

        existing = {
            (a.company_name, a.role_title)
            for a in db.query(Application).filter(Application.user_id == user.id).all()
        }

        added = 0
        for item in ANANYA_APPS:
            if (item["company_name"], item["role_title"]) in existing:
                continue

            row = Application(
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
            db.add(row)
            db.flush()

            db.add(
                Task(
                    application_id=row.id,
                    title=item["task_title"],
                    due_at=datetime.utcnow() + timedelta(days=item["task_days"]),
                    done=False,
                )
            )
            added += 1

        db.commit()
        print(f"Added {added} application(s) for {user.email}.")
    finally:
        db.close()


if __name__ == "__main__":
    main()