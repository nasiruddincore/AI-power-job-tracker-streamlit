import streamlit as st
from app.auth import login_user, register_user
from app.db import SessionLocal


def render_auth_screen() -> None:
    st.markdown(
        """
        <div class="auth-hero">
            <h1>Job Application Tracker Portal</h1>
            <p>Sign in or create an account to track roles, stages, tasks, .ics reminders, and JD match scores.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    tab_login, tab_register = st.tabs(["Sign In", "Create Account"])
    db = SessionLocal()
    try:
        with tab_login:
            with st.form("login_form"):
                st.markdown("#### Sign In")
                email = st.text_input("Email")
                password = st.text_input("Password", type="password")
                if st.form_submit_button("Sign In", type="primary"):
                    ok, msg, user = login_user(db, email, password)
                    if ok and user:
                        st.session_state["user_id"] = user.id
                        st.session_state["user_email"] = user.email
                        st.session_state["user_name"] = user.name or user.email
                        st.rerun()
                    else:
                        st.error(msg)

        with tab_register:
            with st.form("register_form"):
                st.markdown("#### Create Account")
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
                        st.rerun()
                    else:
                        st.error(msg)
    finally:
        db.close()