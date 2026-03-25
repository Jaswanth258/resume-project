import os
import google.generativeai as genai
from typing import Dict, Any
from dotenv import load_dotenv

load_dotenv()

class AIService:
    def __init__(self):
        self.api_key = os.getenv("AI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        if self.api_key:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-2.5-flash')
        else:
            self.model = None

    def detect_intent(self, query: str) -> str:
        query = query.lower()
        if "exam" in query or "timetable" in query:
            return "exam_info"
        elif "revaluation" in query:
            return "revaluation_request"
        elif "attendance" in query:
            return "attendance_lookup"
        elif "fee" in query or "pay" in query:
            return "finance_info"
        elif "course" in query or "register" in query:
            return "course_info"
        else:
            return "general_query"

    def process_query(self, student_name: str, query: str, academic_data: Dict[str, Any]) -> str:
        if not self.model:
            return "AI Service is not configured. Please provide an API key in the .env file."

        prompt = f"""
        Role: You are a professional AI Academic Assistant for the University Portal. 
        Your goal is to assist students with their academic data, attendance, fees, and exam schedules.

        Context for {student_name}:
        {academic_data}

        Student Query: "{query}"

        Instructions:
        1. Access the provided Context to answer the question accurately for {student_name}.
        2. If the query is UNRELATED to university life, academics, attendance, fees, exams, or university policies:
           - Politely decline.
           - Example: "I am only an AI assistant for your university. I can only help you with academic or administrative queries."
        3. If data is missing for a university-related topic, politely explain you don't have that specific record yet.
        4. Revaluation Fee: $20 per subject.
        5. Semester Exams: Starting May 15, 2026.
        6. Keep responses professional, encouraging, and concise.

        Response:
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error generating AI response: {str(e)}"

ai_service = AIService()
