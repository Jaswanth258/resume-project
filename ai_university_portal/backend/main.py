from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .database import engine, Base, get_db
from .models import academic_models
from .services.ai_service import ai_service
from .auth_utils import verify_password, get_password_hash, create_access_token, SECRET_KEY, ALGORITHM
from pydantic import BaseModel, EmailStr
from typing import List, Optional
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
import datetime

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI-Enabled University Portal API")

# Add CORS
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    query: str

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role: str = "student" # "student" or "admin"
    student_id: Optional[str] = None

class Token(BaseModel):
    access_token: str
    token_type: str

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    role: str
    student_id: Optional[str] = None

    class Config:
        from_attributes = True

class QueryResponse(BaseModel):
    id: Optional[int] = None
    student_id: Optional[str] = None
    query: Optional[str] = None
    intent: str
    response: str
    status: str
    department: Optional[str] = None

async def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=401,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    user = db.query(academic_models.User).filter(academic_models.User.email == email).first()
    if user is None:
        raise credentials_exception
    return user

@app.post("/register", response_model=UserResponse)
async def register(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(academic_models.User).filter(academic_models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_password = get_password_hash(user.password)
    new_user = academic_models.User(
        email=user.email,
        hashed_password=hashed_password,
        role=user.role,
        student_id=user.student_id
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(academic_models.User).filter(academic_models.User.email == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    
    access_token = create_access_token(data={"sub": user.email, "role": user.role})
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/")
async def root():
    return {"status": "online", "message": "University Portal AI Backend"}

@app.post("/query", response_model=QueryResponse)
async def handle_query(request: QueryRequest, db: Session = Depends(get_db), current_user: academic_models.User = Depends(get_current_user)):
    # Data Secrecy: Only use the student_id of the logged-in user
    student_id = current_user.student_id
    if not student_id and current_user.role == "student":
        raise HTTPException(status_code=400, detail="User is not linked to a student record")
    
    # If admin, for demo they can query but let's default to a student for now or error
    if current_user.role == "admin":
        student_id = "S123" # Default admin context 
        student_name = "Admin (Preview)"
    else:
        student = db.query(academic_models.Student).filter(academic_models.Student.id == student_id).first()
        student_name = student.name if student else "Student"

    # Context Persistence Fix: Ensure academic context is fetched correctly
    attendance = db.query(academic_models.Attendance).filter(academic_models.Attendance.student_id == student_id).first()
    context = {"attendance": attendance.percentage if attendance else 75.0}

    # Process with AI
    intent = ai_service.detect_intent(request.query)
    response_text = ai_service.process_query(student_name, request.query, context)

    # Log the query and PERSIST correctly
    new_log = academic_models.QueryLog(
        student_id=student_id,
        query_text=request.query,
        intent=intent,
        response=response_text,
        status="Resolved" if intent != "general_query" else "Pending",
        department="Academics"
    )
    db.add(new_log)
    db.commit() # Persistent Commit
    db.refresh(new_log)

    return {
        "id": new_log.id,
        "student_id": student_id,
        "query": request.query,
        "intent": intent,
        "response": response_text,
        "status": new_log.status,
        "department": new_log.department
    }

@app.post("/seed-data")
async def seed_data(db: Session = Depends(get_db)):
    students_data = [
        {"id": "S123", "name": "John Doe", "email": "john@university.edu", "dept": "Computer Science", "pwd": "password123"},
        {"id": "S124", "name": "Alice Smith", "email": "alice@university.edu", "dept": "Mechanical Engineering", "pwd": "password124"},
        {"id": "S125", "name": "Bob Johnson", "email": "bob@university.edu", "dept": "Electrical Engineering", "pwd": "password125"},
        {"id": "S126", "name": "Charlie Brown", "email": "charlie@university.edu", "dept": "Civil Engineering", "pwd": "password126"},
        {"id": "S127", "name": "Diana Prince", "email": "diana@university.edu", "dept": "Fine Arts", "pwd": "password127"},
    ]

    for s in students_data:
        if not db.query(academic_models.Student).filter(academic_models.Student.id == s["id"]).first():
            db.add(academic_models.Student(id=s["id"], name=s["name"], email=s["email"], department=s["dept"]))
            db.add(academic_models.Attendance(student_id=s["id"], course_id="GEN101", percentage=80.0 + (int(s["id"][-1]) * 2)))
            db.add(academic_models.FeeRecord(student_id=s["id"], total_due=2000.0, amount_paid=1500.0, last_payment_date=datetime.datetime.utcnow()))
            
            if not db.query(academic_models.User).filter(academic_models.User.email == s["email"]).first():
                db.add(academic_models.User(
                    email=s["email"],
                    hashed_password=get_password_hash(s["pwd"]),
                    role="student",
                    student_id=s["id"]
                ))

    # Add Admin if not exists
    if not db.query(academic_models.User).filter(academic_models.User.email == "admin@university.edu").first():
        db.add(academic_models.User(
            email="admin@university.edu",
            hashed_password=get_password_hash("admin123"),
            role="admin",
            student_id=None
        ))
    
    db.commit()
    return {"message": "Mock data for 5 students seeded successfully"}
    return {"message": "Full demo data with users seeded"}

@app.get("/admin/queries", response_model=List[QueryResponse])
async def get_all_queries(db: Session = Depends(get_db), current_user: academic_models.User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")
    # In a real app, this would need admin authentication
    logs = db.query(academic_models.QueryLog).order_by(academic_models.QueryLog.created_at.desc()).all()
    # Manual conversion to QueryResponse with added ID
    return [
        {
            "id": log.id,
            "student_id": log.student_id,
            "query": log.query_text,
            "intent": log.intent,
            "response": log.response,
            "status": log.status,
            "department": log.department
        } for log in logs
    ]

@app.patch("/admin/queries/{query_id}")
async def update_query_status(query_id: int, status: str, db: Session = Depends(get_db), current_user: academic_models.User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")
    log = db.query(academic_models.QueryLog).filter(academic_models.QueryLog.id == query_id).first()
    if not log:
        raise HTTPException(status_code=404, detail="Query log not found")
    log.status = status
    db.commit()
    return {"message": f"Query status updated to {status}"}

@app.get("/student/me/academic-summary")
async def get_academic_summary(db: Session = Depends(get_db), current_user: academic_models.User = Depends(get_current_user)):
    student_id = current_user.student_id
    if not student_id:
        raise HTTPException(status_code=400, detail="User is not linked to a student record")
    student = db.query(academic_models.Student).filter(academic_models.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    attendance = db.query(academic_models.Attendance).filter(academic_models.Attendance.student_id == student_id).all()
    fees = db.query(academic_models.FeeRecord).filter(academic_models.FeeRecord.student_id == student_id).first()
    
    return {
        "student_name": student.name,
        "department": student.department,
        "attendance": [
            {"course_id": a.course_id, "percentage": a.percentage} for a in attendance
        ],
        "fees": {
            "total_due": fees.total_due if fees else 0,
            "amount_paid": fees.amount_paid if fees else 0,
            "pending": (fees.total_due - fees.amount_paid) if fees else 0
        }
    }
