from datetime import datetime, timedelta
import streamlit as st
from app.auth import login_user, register_user
from app.csv_import import parse_jd_quick_add
from app.db import Application, SessionLocal, Task, init_db
from app.ics_export import build_ics_content
from app.nlp import extract_jd_skills

st.set_page_config(
    page_title="Job Tracker — Auth & Smoke Test",
    page_icon="🧪",
    layout="wide",
)

init_db()


def render_auth_tabs() -> None:
    st.title("Job Application Tracker Portal")
    st.caption("Test account registration, sign-in, and core app workflows.")

    tab_login, tab_register = st.tabs(["Sign In", "Create Account"])
    db = SessionLocal()
    try:
        with tab_login:
            with st.form("login_form"):
                email = st.text_input("Email")
                password = st.text_input("Password", type="password")
                if st.form_submit_button("Sign In", type="primary"):
                    ok, msg, user = login_user(db, email, password)
                    if ok and user:
                        st.session_state["user_id"] = user.id
                        st.session_state["user_email"] = user.email
                        st.session_state["user_name"] = user.name or user.email
                        st.success(msg)
                        st.rerun()
                    else:
                        st.error(msg)

        with tab_register:
            with st.form("register_form"):
                name = st.text_input("Full Name (optional)")
                email = st.text_input("Email", key="reg_email")
                password = st.text_input(
                    "Password (min 6 chars)", type="password", key="reg_pw"
                )
                if st.form_submit_button("Create Account", type="primary"):
                    ok, msg, user = register_user(db, email, password, name)
                    if ok and user:
                        st.session_state["user_id"] = user.id
                        st.session_state["user_email"] = user.email
                        st.session_state["user_name"] = user.name or user.email
                        st.success(msg)
                        st.rerun()
                    else:
                        st.error(msg)
    finally:
        db.close()


def run_smoke_checks(user_id: int) -> list[tuple[str, bool, str]]:
    results: list[tuple[str, bool, str]] = []

    # 1. NLP skill extraction + match score check
    nlp_res = extract_jd_skills(
        "Looking for Python, FastAPI, Docker, and SQL engineer.",
        ["python", "sql"],
    )
    results.append(
        (
            "JD Keyword Matcher",
            nlp_res["match_score"] == 50 and "docker" in nlp_res["missing_skills"],
            f"Score={nlp_res['match_score']}%, Missing={nlp_res['missing_skills']}",
        )
    )

    # 2. Quick-Add JD parser check
    parsed = parse_jd_quick_add(
        "Role: Backend Engineer\nCompany: TestCorp\nBuild APIs.",
        "https://example.com/job",
    )
    results.append(
        (
            "Quick-Add JD Parser",
            parsed["role_title"] == "Backend Engineer"
            and parsed["company_name"] == "TestCorp",
            f"Parsed {parsed['role_title']} @ {parsed['company_name']}",
        )
    )

    # 3. .ICS reminder generation check
    ics_text = build_ics_content(
        uid="smoke-test-1",
        title="Mock Interview Prep",
        description="Review system design notes",
        due_at=datetime.utcnow() + timedelta(hours=2),
    )
    results.append(
        (
            ".ICS Calendar Export",
            "BEGIN:VCALENDAR" in ics_text and "BEGIN:VEVENT" in ics_text,
            "Generated valid VCALENDAR / VEVENT payload",
        )
    )

    # 4. SQLite read/write check for signed-in user
    db = SessionLocal()
    try:
        app_count = db.query(Application).filter(Application.user_id == user_id).count()
        task_count = (
            db.query(Task)
            .join(Application, Task.application_id == Application.id)
            .filter(Application.user_id == user_id)
            .count()
        )
        results.append(
            (
                "SQLite Database",
                True,
                f"Connected — {app_count} application(s), {task_count} task(s)",
            )
        )
    except Exception as exc:
        results.append(("SQLite Database", False, str(exc)))
    finally:
        db.close()

    return results


def main() -> None:
    if "user_id" not in st.session_state:
        render_auth_tabs()
        return

    st.success(
        f"Signed in as **{st.session_state.get('user_name')}** ({st.session_state.get('user_email')})"
    )

    col1, col2 = st.columns([1, 3])
    if col1.button("Sign Out"):
        for k in ["user_id", "user_email", "user_name"]:
            st.session_state.pop(k, None)
        st.rerun()

    if col2.button("Run App Health & Smoke Tests", type="primary"):
        checks = run_smoke_checks(int(st.session_state["user_id"]))
        for label, passed, detail in checks:
            if passed:
                st.success(f"**{label}:** {detail}")
            else:
                st.error(f"**{label}:** {detail}")


if __name__ == "__main__":
    main()