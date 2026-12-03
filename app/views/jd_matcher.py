import streamlit as st
from app.db import Application, SessionLocal
from app.nlp import extract_jd_skills


def render_jd_matcher(user_id: int) -> None:
    st.subheader("JD Keyword Extractor & Resume Match Score")

    db = SessionLocal()
    try:
        apps = (
            db.query(Application)
            .filter(Application.user_id == user_id)
            .order_by(Application.created_at.desc())
            .all()
        )

        app_options = {f"{a.role_title} @ {a.company_name} (#{a.id})": a for a in apps}
        selected_label = st.selectbox(
            "Link to an existing application (optional)",
            options=["-- None (Standalone Check) --"] + list(app_options.keys()),
        )
        linked_app = app_options.get(selected_label) if selected_label != "-- None (Standalone Check) --" else None

        default_jd = linked_app.jd_text if (linked_app and linked_app.jd_text) else ""
        jd_input = st.text_area("Job Description Text", value=default_jd, height=180)
        resume_skills_raw = st.text_input(
            "Your Resume / Profile Skills (comma-separated)",
            value="python, sql, react, docker, git, rest",
        )

        if st.button("Analyze JD & Compute Match Score", type="primary"):
            user_skills = [s.strip() for s in resume_skills_raw.split(",") if s.strip()]
            result = extract_jd_skills(jd_input, user_skills)

            st.metric("Resume Keyword Match Score", f"{result['match_score']}%")
            c1, c2 = st.columns(2)
            with c1:
                st.markdown("**Detected JD Skills**")
                st.write(", ".join(result["skills"]) if result["skills"] else "None detected")
            with c2:
                st.markdown("**Missing Skills to Highlight / Add**")
                st.write(
                    ", ".join(result["missing_skills"])
                    if result["missing_skills"]
                    else "No missing skills from detected list!"
                )

            if linked_app:
                linked_app.jd_text = jd_input
                linked_app.skills_csv = ",".join(result["skills"])
                db.commit()
                st.success(f"Saved {len(result['skills'])} extracted skills to {linked_app.role_title}.")
    finally:
        db.close()