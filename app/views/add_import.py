import streamlit as st
from app.csv_import import import_applications_from_csv, parse_jd_quick_add
from app.db import STAGES, Application, SessionLocal


def render_add_import(user_id: int) -> None:
    st.subheader("Add Application, Quick-Add JD & CSV Import")

    tab_manual, tab_quick, tab_csv = st.tabs(
        ["Add Application", "Quick-Add from JD", "CSV Bulk Import"]
    )

    db = SessionLocal()
    try:
        with tab_manual:
            with st.form("create_app_form", clear_on_submit=True):
                col1, col2 = st.columns(2)
                company_name = col1.text_input("Company Name *", placeholder="e.g., Linear")
                role_title = col2.text_input("Role Title *", placeholder="e.g., Full-Stack Engineer")

                col3, col4, col5 = st.columns(3)
                stage = col3.selectbox("Stage", STAGES, index=STAGES.index("APPLIED"))
                location = col4.text_input("Location", placeholder="Remote / Bengaluru")
                source = col5.text_input("Source", placeholder="LinkedIn / Referral")

                url = st.text_input("Job Posting URL", placeholder="https://...")
                salary_note = st.text_input("Compensation / Offer Note", placeholder="e.g., $120k or 18 LPA")
                jd_text = st.text_area("Job Description (optional, for keyword matching)", height=140)

                if st.form_submit_button("Create Application"):
                    if not company_name.strip() or not role_title.strip():
                        st.error("Company Name and Role Title are required.")
                    else:
                        new_app = Application(
                            user_id=user_id,
                            company_name=company_name.strip(),
                            role_title=role_title.strip(),
                            stage=stage,
                            location=location.strip() or None,
                            source=source.strip() or None,
                            url=url.strip() or None,
                            salary_note=salary_note.strip() or None,
                            jd_text=jd_text.strip() or None,
                        )
                        db.add(new_app)
                        db.commit()
                        st.success(f"Added {role_title.strip()} at {company_name.strip()}.")

        with tab_quick:
            st.caption("Paste a job description below to pre-fill company and role details automatically.")
            with st.form("quick_add_form", clear_on_submit=True):
                q_url = st.text_input("Job URL (optional)")
                q_stage = st.selectbox("Initial Stage", STAGES, index=0, key="quick_stage")
                q_jd = st.text_area(
                    "Paste Job Description *",
                    height=180,
                    placeholder="Role: Backend Python Engineer\nCompany: Acme Cloud\nResponsibilities...",
                )
                if st.form_submit_button("Extract & Save Application"):
                    if not q_jd.strip():
                        st.error("Please paste job description text first.")
                    else:
                        parsed = parse_jd_quick_add(q_jd, q_url)
                        created = Application(
                            user_id=user_id,
                            company_name=parsed["company_name"] or "Target Company",
                            role_title=parsed["role_title"] or "Software Role",
                            url=parsed["url"],
                            jd_text=parsed["jd_text"],
                            source="Quick-Add JD",
                            stage=q_stage,
                        )
                        db.add(created)
                        db.commit()
                        st.success(
                            f"Saved **{created.role_title}** @ **{created.company_name}**."
                        )

        with tab_csv:
            st.caption("Expected CSV headers: `company,roleTitle,url,stage,location,source`")
            sample_csv = (
                "company,roleTitle,url,stage,location,source\n"
                "Vercel,Frontend Engineer,https://vercel.com/careers,APPLIED,Remote,LinkedIn\n"
                "Datadog,Backend Engineer,https://careers.datadoghq.com,OA,New York,Referral\n"
            )
            st.download_button(
                "Download Sample CSV",
                data=sample_csv,
                file_name="sample_applications.csv",
                mime="text/csv",
            )
            uploaded = st.file_uploader("Upload CSV file", type=["csv"])
            if uploaded is not None and st.button("Import CSV"):
                count, errs = import_applications_from_csv(db, user_id, uploaded.getvalue())
                st.success(f"Imported {count} application(s).")
                for err in errs:
                    st.warning(err)
    finally:
        db.close()