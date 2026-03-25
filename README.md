# ConceptLens AI

## Overview

ConceptLens AI is an intelligent learning system designed to identify conceptual gaps in student understanding rather than simply evaluating answers as correct or incorrect. The system focuses on diagnosing *why* a mistake occurs and guiding the learner toward improvement through structured feedback and personalized learning paths.

It combines Retrieval-Augmented Generation (RAG), vector search (FAISS), generative AI (Google Gemini), and symbolic mathematics (SymPy) to create a modern AI-powered tutoring experience.

---

## Key Features

- Concept gap detection instead of basic answer validation  
- Structured AI feedback (correctness, mistake type, concept level)  
- Personalized learning path using knowledge graph  
- Exact mathematical validation using SymPy  
- Student performance tracking with visual dashboard  
- Context-aware explanations using RAG pipeline  

---

## System Architecture

![Architecture Diagram](assets/architecture.png)

The system follows a modular architecture combining retrieval, reasoning, evaluation, and visualization layers.

---

## Workflow

![Flow Diagram](assets/flow.png)

### Flow Explanation

1. User provides a question and answer  
2. System retrieves relevant concept using FAISS  
3. Context + input is processed through Gemini (RAG pipeline)  
4. Structured feedback is generated  
5. Math validation is performed using SymPy  
6. Student model is updated  
7. Knowledge graph suggests learning path  
8. Dashboard visualizes progress  

---

## Core Technologies

- Streamlit (Frontend Interface)  
- Python (Backend Logic)  
- FAISS (Vector Database)  
- Sentence Transformers (Embeddings)  
- Google Gemini (AI Reasoning)  
- SymPy (Mathematical Validation)  
- Plotly (Dashboard Visualization)  

---

## Project Structure
ConceptLens-AI/
│
├── app.py
├── vector_db.py
├── rag_pipeline.py
├── knowledge_graph.py
├── dashboard.py
├── student_model.py
├── math_solver.py
├── requirements.txt
│
├── data/
│ ├── concepts.txt
│ └── knowledge_graph.json
│
├── assets/
│ ├── architecture.png
│ ├── flow.png
│ ├── dashboard.png
│ └── ui.png
│
└── README.md

## Innovation

ConceptLens AI introduces a shift from answer evaluation to conceptual diagnosis. Instead of telling students *what is wrong*, it explains *why it is wrong* and *how to improve*.  

The integration of RAG with a knowledge graph and student modeling enables adaptive learning, making the system closer to a personalized AI tutor rather than a traditional educational tool.

---

## Future Scope

- Image-based question solving  
- Voice-based interaction  
- Multi-user learning profiles  
- Advanced knowledge graph automation  

---

## Conclusion

ConceptLens AI demonstrates the potential of AI in transforming education into a more personalized and insight-driven experience. By focusing on conceptual understanding, the system enables meaningful learning rather than surface-level evaluation.

---

## Author

Anshika Singh
