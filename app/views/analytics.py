import pandas as pd
import plotly.express as px
import streamlit as st
from app.db import STAGES, Application, SessionLocal


def render_analytics(user_id: int) -> None:
    st.subheader("Pipeline Funnel & Application Analytics")

    db = SessionLocal()
    try:
        apps = db.query(Application).filter(Application.user_id == user_id).all()
    finally:
        db.close()

    if not apps:
        st.info("Add applications to view funnel and weekly charts.")
        return

    df = pd.DataFrame(
        [
            {
                "id": a.id,
                "company": a.company_name,
                "role": a.role_title,
                "stage": a.stage,
                "created_at": a.created_at,
            }
            for a in apps
        ]
    )

    total_apps = len(df)
    responded_stages = {"OA", "SCREEN", "TECH", "HM", "OFFER", "ACCEPTED"}
    responded_count = int(df["stage"].isin(responded_stages).sum())
    offers_count = int(df["stage"].isin({"OFFER", "ACCEPTED"}).sum())

    response_rate = round((responded_count / total_apps) * 100, 1) if total_apps else 0.0
    offer_rate = round((offers_count / total_apps) * 100, 1) if total_apps else 0.0

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Applications", total_apps)
    m2.metric("Active / Responded", responded_count)
    m3.metric("Response Rate", f"{response_rate}%")
    m4.metric("Offer Rate", f"{offer_rate}%")

    col_left, col_right = st.columns(2)

    with col_left:
        stage_counts = [
            {"stage": s, "count": int((df["stage"] == s).sum())}
            for s in STAGES
        ]
        funnel_df = pd.DataFrame(stage_counts)
        fig_funnel = px.bar(
            funnel_df,
            x="stage",
            y="count",
            title="Applications by Stage",
            labels={"stage": "Stage", "count": "Applications"},
        )
        st.plotly_chart(fig_funnel, use_container_width=True)

    with col_right:
        df["week"] = pd.to_datetime(df["created_at"]).dt.to_period("W").dt.start_time
        weekly_df = (
            df.groupby("week", as_index=False)["id"]
            .count()
            .rename(columns={"id": "applications"})
            .sort_values("week")
        )
        fig_week = px.line(
            weekly_df,
            x="week",
            y="applications",
            markers=True,
            title="Applications Over Time (Weekly)",
            labels={"week": "Week Starting", "applications": "Count"},
        )
        st.plotly_chart(fig_week, use_container_width=True)