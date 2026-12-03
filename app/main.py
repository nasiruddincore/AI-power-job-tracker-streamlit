import streamlit as st
from app.db import init_db
from app.theme import apply_theme
from app.views.add_import import render_add_import
from app.views.analytics import render_analytics
from app.views.auth_view import render_auth_screen
from app.views.jd_matcher import render_jd_matcher
from app.views.pipeline import render_pipeline

st.set_page_config(
    page_title="Job Application Tracker Portal",
    page_icon="📌",
    layout="wide",
)

apply_theme()
init_db()


def main() -> None:
    if "user_id" not in st.session_state:
        render_auth_screen()
        return

    with st.sidebar:
        st.markdown(f"### {st.session_state.get('user_name', 'User')}")
        st.caption(st.session_state.get("user_email", ""))
        nav = st.radio(
            "Navigation",
            options=[
                "Pipeline Board",
                "Add & Import",
                "JD Keyword Matcher",
                "Analytics",
            ],
        )
        st.divider()
        if st.button("Sign Out", use_container_width=True):
            for k in ["user_id", "user_email", "user_name", "selected_app_id"]:
                st.session_state.pop(k, None)
            st.rerun()

    user_id = int(st.session_state["user_id"])
    if nav == "Pipeline Board":
        render_pipeline(user_id)
    elif nav == "Add & Import":
        render_add_import(user_id)
    elif nav == "JD Keyword Matcher":
        render_jd_matcher(user_id)
    elif nav == "Analytics":
        render_analytics(user_id)


if __name__ == "__main__":
    main()