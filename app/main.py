from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import List, Optional
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="JobConnect API",
    description="Lightweight Job Board API built with FastAPI",
    version="1.0.0"
)

# --- Data Models ---
class JobCreate(BaseModel):
    title: str = Field(..., example="Full Stack Engineer")
    company: str = Field(..., example="TechCorp")
    location: str = Field(..., example="Remote (India)")
    description: str = Field(..., example="Responsible for building FastAPI microservices.")
    salary: Optional[str] = Field(None, example="$80,000 - $100,000")

class Job(JobCreate):
    id: int

# --- In-Memory Database (Mock Data) ---
jobs_db: List[Job] = [
    Job(
        id=1,
        title="Software Developer",
        company="FastCorp",
        location="Hyderabad, India",
        description="Looking for a Python & React developer.",
        salary="₹12,000,000 / yr"
    ),
    Job(
        id=2,
        title="Backend Engineer",
        company="DataCloud",
        location="Remote",
        description="FastAPI, PostgreSQL, and AWS expertise required.",
        salary="₹15,000,000 / yr"
    )
]


app = FastAPI()

# Add CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",      # Added local Next.js IP variant
        "http://localhost:8000",
        "http://127.0.0.1:8000",      # Added http:// prefix
        "https://job-app-mu-silk.vercel.app",
        "https://job-app-beige-ten.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# --- API Endpoints ---
# @app.get("/")
@app.get("/")
def root():
    return {"message": "Hello from FastAPI on Vercel"}
 
@app.get("/api/health")
def health_check():
    return {"status": "ok", "service": "JobConnect API"}

@app.get("/api/jobs", response_model=List[Job])
def get_jobs(search: Optional[str] = Query(None, description="Search jobs by title or location")):
    if search:
        query = search.lower()
        return [
            job for job in jobs_db
            if query in job.title.lower() or query in job.location.lower()
        ]
    return jobs_db

@app.get("/api/jobs/{job_id}", response_model=Job)
def get_job(job_id: int):
    for job in jobs_db:
        if job.id == job_id:
            return job
    raise HTTPException(status_code=404, detail="Job not found")

@app.post("/api/jobs", response_model=Job, status_code=201)
def create_job(job: JobCreate):
    new_id = len(jobs_db) + 1 if jobs_db else 1
    new_job = Job(id=new_id, **job.model_dump())
    jobs_db.append(new_job)
    return new_job