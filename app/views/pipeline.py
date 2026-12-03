from datetime import datetime, time
import streamlit as st
from app.ics_export import build_ics_content, save_ics_file
from app.db import STAGES, Application, Contact, SessionLocal, Task


def render_pipeline(user_id: int) -> None:
    st.subheader("Application Pipeline & Workspace")

    db = SessionLocal()
    try:
        search_q = st.text_input(
            "Search role or company",
            placeholder="e.g., Backend Engineer, Stripe, Remote",
        ).strip().lower()

        query = db.query(Application).filter(Application.user_id == user_id)
        apps = query.order_by(Application.updated_at.desc()).all()

        if search_q:
            apps = [
                a
                for a in apps
                if search_q in (a.role_title or "").lower()
                or search_q in (a.company_name or "").lower()
                or search_q in (a.location or "").lower()
            ]

        if not apps:
            st.info("No applications found yet. Add one in **Add & Import**.")
            return

        board_stages = ["SAVED", "APPLIED", "OA", "SCREEN", "TECH", "HM", "OFFER", "ACCEPTED"]
        cols = st.columns(4)

        for idx, stage in enumerate(board_stages):
            stage_apps = [a for a in apps if a.stage == stage]
            with cols[idx % 4]:
                st.markdown(f"**{stage}** ({len(stage_apps)})")
                for app_item in stage_apps:
                    with st.container(border=True):
                        st.markdown(f"**{app_item.role_title}**")
                        st.caption(
                            f"{app_item.company_name}"
                            + (f" • {app_item.location}" if app_item.location else "")
                        )
                        new_stage = st.selectbox(
                            "Stage",
                            options=STAGES,
                            index=STAGES.index(app_item.stage),
                            key=f"stage_{app_item.id}",
                            label_visibility="collapsed",
                        )
                        if new_stage != app_item.stage:
                            app_item.stage = new_stage
                            db.commit()
                            st.rerun()

                        if st.button("Manage Details", key=f"open_{app_item.id}", use_container_width=True):
                            st.session_state["selected_app_id"] = app_item.id
                            st.rerun()

        selected_id = st.session_state.get("selected_app_id")
        selected_app = (
            db.query(Application)
            .filter(Application.id == selected_id, Application.user_id == user_id)
            .first()
            if selected_id
            else None
        )

        if selected_app:
            st.divider()
            st.markdown(f"### Details: {selected_app.role_title} @ {selected_app.company_name}")
            col_meta1, col_meta2, col_meta3 = st.columns(3)
            col_meta1.metric("Current Stage", selected_app.stage)
            col_meta2.write(f"**Source:** {selected_app.source or 'N/A'}")
            col_meta3.write(f"**Salary Note:** {selected_app.salary_note or 'N/A'}")
            if selected_app.url:
                st.write(f"**Posting URL:** {selected_app.url}")

            tab_tasks, tab_notes, tab_docs, tab_contacts = st.tabs(
                ["Tasks & .ICS Reminders", "Notes", "Documents", "Contacts"]
            )

            with tab_tasks:
                tasks = (
                    db.query(Task)
                    .filter(Task.application_id == selected_app.id)
                    .order_by(Task.due_at.asc())
                    .all()
                )
                for t in tasks:
                    c1, c2, c3 = st.columns([4, 2, 2])
                    checked = c1.checkbox(
                        f"{t.title} (Due: {t.due_at.strftime('%Y-%m-%d %H:%M UTC')})",
                        value=t.done,
                        key=f"task_done_{t.id}",
                    )
                    if checked != t.done:
                        t.done = checked
                        db.commit()
                        st.rerun()

                    ics_str = build_ics_content(
                        uid=f"task-{t.id}",
                        title=f"Reminder: {t.title} ({selected_app.role_title})",
                        description=f"Company: {selected_app.company_name} | Stage: {selected_app.stage}",
                        due_at=t.due_at,
                    )
                    save_ics_file(f"reminder_task_{t.id}.ics", ics_str)
                    c2.download_button(
                        "Download .ICS",
                        data=ics_str,
                        file_name=f"reminder_task_{t.id}.ics",
                        mime="text/calendar",
                        key=f"ics_{t.id}",
                    )
                    if c3.button("Delete", key=f"del_task_{t.id}"):
                        db.delete(t)
                        db.commit()
                        st.rerun()

                with st.form(f"new_task_form_{selected_app.id}", clear_on_submit=True):
                    st.markdown("**Add Follow-Up Task / Interview Reminder**")
                    t_title = st.text_input("Task title", placeholder="Complete OA / Follow up with recruiter")
                    d_col, tm_col = st.columns(2)
                    due_date = d_col.date_input("Due date")
                    due_time = tm_col.time_input("Due time (UTC)", value=time(10, 0))
                    if st.form_submit_button("Add Task"):
                        if t_title.strip():
                            due_dt = datetime.combine(due_date, due_time)
                            new_task = Task(
                                application_id=selected_app.id,
                                title=t_title.strip(),
                                due_at=due_dt,
                            )
                            db.add(new_task)
                            db.commit()
                            st.success("Task added and .ICS calendar event prepared.")
                            st.rerun()

            with tab_notes:
                notes_val = st.text_area(
                    "Interview & Application Notes",
                    value=selected_app.notes_text or "",
                    height=160,
                )
                if st.button("Save Notes", key=f"save_notes_{selected_app.id}"):
                    selected_app.notes_text = notes_val
                    db.commit()
                    st.success("Notes saved.")

            with tab_docs:
                resume_val = st.text_input(
                    "Tailored Resume Path / Link",
                    value=selected_app.resume_ref or "",
                    placeholder="e.g., resumes/stripe_backend_v2.pdf or Drive URL",
                )
                cover_val = st.text_input(
                    "Cover Letter Path / Link",
                    value=selected_app.cover_ref or "",
                    placeholder="e.g., cover_letters/stripe_cl.pdf",
                )
                if st.button("Save Document References", key=f"save_docs_{selected_app.id}"):
                    selected_app.resume_ref = resume_val.strip() or None
                    selected_app.cover_ref = cover_val.strip() or None
                    db.commit()
                    st.success("Document references saved.")

            with tab_contacts:
                contacts = (
                    db.query(Contact)
                    .filter(
                        Contact.user_id == user_id,
                        Contact.company_name == selected_app.company_name,
                    )
                    .all()
                )
                for c in contacts:
                    st.write(
                        f"**{c.name}** — {c.title or 'Contact'} "
                        + (f"({c.email})" if c.email else "")
                    )
                with st.form(f"add_contact_{selected_app.id}", clear_on_submit=True):
                    c_name = st.text_input("Contact name")
                    c_email = st.text_input("Contact email")
                    c_title = st.text_input("Role / Title", placeholder="Recruiter / Hiring Manager")
                    if st.form_submit_button("Save Contact"):
                        if c_name.strip():
                            db.add(
                                Contact(
                                    user_id=user_id,
                                    company_name=selected_app.company_name,
                                    name=c_name.strip(),
                                    email=c_email.strip() or None,
                                    title=c_title.strip() or None,
                                )
                            )
                            db.commit()
                            st.success("Contact saved.")
                            st.rerun()
    finally:
        db.close()