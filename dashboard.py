import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from student_model import load_progress

def show_dashboard():

    data = load_progress()

    if not data:
        st.warning("No learning data yet.")
        return

    concepts = []
    scores = []

    for concept, stats in data.items():

        total = stats["correct"] + stats["wrong"]

        if total == 0:
            accuracy = 0
        else:
            accuracy = (stats["correct"] / total) * 100

        concepts.append(concept)
        scores.append(accuracy)

    st.subheader("📊 Student Knowledge Radar")

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=scores,
        theta=concepts,
        fill='toself'
    ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )
        ),
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)