# AI-Enabled University Portal

Developed a backend-integrated academic portal to automate student query handling using AI-based request processing.

## Core Features Explanations

### 1️⃣ AI Query Handling System
Students can ask questions like:
- “When is the semester exam?”
- “How to apply for revaluation?”
- “What is my attendance?”

The AI automatically answers using stored university data.
**Benefits:** Reduces staff workload and provides instant responses for students.

### 2️⃣ Backend Integrated Academic Data
The portal connects to backend systems such as:
- Student database
- Course details
- Attendance records
- Examination schedules
- Fee details

### 3️⃣ Automated Query Routing
If AI cannot answer:
- Query is categorized
- Sent to the correct department (Academics, Exams, Finance, Hostel, etc.)

### 4️⃣ Structured Request Processing Logic
Instead of random queries, requests follow structured logic:
`Student Query` ➔ `Intent Detection` ➔ `Database Lookup` ➔ `Response Generation`

### 5️⃣ Student Self-Service Dashboard
Students can:
- Track submitted queries
- View responses
- Check status of requests (Pending, In Progress, Resolved)

### 6️⃣ Admin Dashboard
Admin/Staff can:
- View student queries
- Respond manually if AI fails
- Monitor system usage
- Manage student data

### 7️⃣ Notification System
Students receive updates via Email, Portal notifications, and SMS (optional).

## System Architecture
`Student Portal` ➔ `AI Query Engine` ➔ `Intent Detection` ➔ `Backend Database` ➔ `Response Generator` ➔ `Student Dashboard`

## Technology Stack
- **Frontend:** React / Angular / HTML CSS JS
- **Backend:** Node.js / Django / Spring Boot
- **Database:** MySQL / PostgreSQL / MongoDB
- **AI:** NLP models, Chatbot APIs, Python AI services

## Example Prompts
1. "What is the exam timetable for my semester?"
2. "How can I apply for revaluation of my exam paper?"
3. "What is my attendance percentage for this semester?"
4. "When is the last date to pay the semester fees?"
5. "Show my registered courses for this semester."
