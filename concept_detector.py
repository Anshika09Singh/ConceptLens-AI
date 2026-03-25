import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-3-flash-preview")

def detect_concept_gap(question, student_answer):

    prompt = f"""
You are an AI tutor.

Question:
{question}

Student Answer:
{student_answer}

1 Identify if the answer is correct
2 If wrong identify the concept gap
3 Explain the concept simply
4 Generate a similar practice question
"""

    response = model.generate_content(prompt)

    return response.text