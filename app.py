import streamlit as st
from vector_db import build_vector_db, search_concept
from rag_pipeline import generate_rag_answer
from knowledge_graph import get_related_concepts
from dashboard import show_dashboard
from student_model import update_progress
from math_solver import solve_math

st.set_page_config(
    page_title="ConceptLens AI",
    page_icon="🧠",
    layout="wide"
)

build_vector_db("data/concepts.txt")

# HERO SECTION 
st.markdown("""
<style>
.big-title {
    font-size: 48px;
    font-weight: 700;
    text-align: center;
}
.subtitle {
    text-align: center;
    font-size: 18px;
    color: grey;
}
.card {
    padding: 20px;
    border-radius: 15px;
    background-color: #f5f5f5;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="big-title">🧠 ConceptLens AI</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">AI-Powered Concept Gap Detection & Personalized Learning</div>', unsafe_allow_html=True)

st.divider()

#  FEATURE CARDS 
colf1, colf2, colf3 = st.columns(3)

with colf1:
    st.markdown("### 🎯 Concept Gap Detection")
    st.write("Identify exactly where students go wrong.")

with colf2:
    st.markdown("### 🧠 AI Tutor")
    st.write("Get personalized explanations instantly.")

with colf3:
    st.markdown("### 📊 Smart Dashboard")
    st.write("Track learning progress visually.")

st.divider()

# INPUT SECTION 
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### 📘 Enter Your Question")

    question = st.text_area(
        "",
        placeholder="Example: Solve x² - 5x + 6 = 0"
    )

    answer = st.text_area(
        "",
        placeholder="Your answer..."
    )

    analyze = st.button("🚀 Analyze Now")

with col2:
    st.markdown("""
    ### 💡 How It Works
    - Enter your question  
    - Submit your answer  
    - AI detects your mistake  
    - Get explanation + practice  
    """)

#  ANALYSIS 
if analyze and question and answer:

    docs = search_concept(question)

    if not docs:
        st.error("No relevant concept found.")
        st.stop()

    result = generate_rag_answer(question, answer, docs)

    concept = docs[0].split(":")[0]

    correctness = ""
    gap = ""
    explanation = ""
    practice = ""
    mistake = ""
    level = ""

    for line in result.split("\n"):
        if "Correctness:" in line:
            correctness = line
        elif "Concept Gap:" in line:
            gap = line
        elif "Explanation:" in line:
            explanation = line
        elif "Practice Question:" in line:
            practice = line
        elif "Mistake Type:" in line:
            mistake = line
        elif "Concept Level:" in line:
            level = line

    correct = False
    if "correct" in correctness.lower() and "incorrect" not in correctness.lower():
        correct = True

    solution = solve_math(question)

    if solution is not None:
        if str(solution) not in answer:
            correct = False

    update_progress(concept, correct)

    st.divider()

    #  RESULT CARDS 
    colA, colB = st.columns(2)

    with colA:
        st.markdown("### 📚 Concept Insight")
        for d in docs:
            st.success(d)

        if solution is not None:
            st.markdown("### 🧮 Exact Solution")
            st.info(solution)

    with colB:
        st.markdown("### 🤖 AI Feedback")

        st.markdown(f"#### {correctness}")
        st.markdown(f"**{gap}**")

        st.write("🔍", mistake)
        st.write("📊", level)

        st.write(explanation)
        st.success(practice)

    st.divider()

    #  LEARNING PATH 
    related = get_related_concepts(concept)

    if related:

        st.markdown("### 🧭 Learning Path")

        col3, col4, col5 = st.columns(3)

        if "prerequisite" in related:
            with col3:
                st.markdown("#### 🔹 Prerequisites")
                for p in related["prerequisite"]:
                    st.write("•", p)

        if "methods" in related:
            with col4:
                st.markdown("#### 🔹 Methods")
                for m in related["methods"]:
                    st.write("•", m)

        if "related" in related:
            with col5:
                st.markdown("#### 🔹 Related")
                for r in related["related"]:
                    st.write("•", r)

#  DASHBOARD 
st.divider()

st.markdown("## 📊 Your Learning Dashboard")

show_dashboard()