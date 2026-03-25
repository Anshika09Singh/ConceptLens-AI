import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-3-flash-preview")

def generate_rag_answer(question, student_answer, retrieved_docs):

    context = "\n".join(retrieved_docs)

    prompt = f"""
You are an expert AI tutor.

Analyze the student's answer deeply.

Return STRICTLY in this format:

Correctness: Correct or Incorrect
Concept Gap: (exact concept name)
Mistake Type: (what exactly student did wrong)
Concept Level: (Beginner / Intermediate / Advanced)
Explanation: (simple explanation)
Practice Question: (one question)

Context:
{context}

Question:
{question}

Student Answer:
{student_answer}
"""

    response = model.generate_content(prompt)

    return response.text