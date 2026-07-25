# JobConnect - Modern Job Board Platform

A fast, scalable Job Board web application built as part of a technical project assessment.

## 🚀 Tech Stack
- **Backend:** Python FastAPI, Pydantic
- **Frontend:** Next.js (TypeScript), Tailwind CSS
- **Deployment:** Vercel (Serverless Python + Next.js)
- **CI/CD:** GitHub Actions

## 💡 Business Value
JobConnect addresses hiring inefficiency by offering a lightweight, high-performance platform for companies to publish open roles and candidates to search and apply seamlessly.

## 🛠️ Local Development Setup

### 1. Backend (FastAPI)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r api/requirements.txt
uvicorn api.main:app --reload