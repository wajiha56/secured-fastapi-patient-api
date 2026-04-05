# 🐝 Secured FastAPI Patient API

A production-ready, fully secured FastAPI backend designed to manage sensitive data with **API Key Authentication**, ensuring only authorized access. This project demonstrates modern backend engineering practices, security implementation, and cloud deployment readiness.

---

## 🚀 Features

- 🔐 API Key Authentication (`X-API-Key`)
- 🛡️ Protected Endpoints (403 Forbidden for unauthorized users)
- 📦 CRUD Operations (Create & Retrieve Patient Data)
- ⚡ High-performance FastAPI framework
- 🧠 Data validation using Pydantic
- 🗄️ Database integration with SQLAlchemy & SQLite
- 📄 Interactive Swagger UI (`/docs`)
- ☁️ Cloud Deployment Ready (Render)

---

## 🏗️ Tech Stack

- **Backend Framework:** FastAPI  
- **Language:** Python 3  
- **Database:** SQLite  
- **ORM:** SQLAlchemy  
- **Validation:** Pydantic  
- **Server:** Uvicorn  
- **Environment Management:** python-dotenv  

---

## 🔐 Authentication Flow

This API uses a secure API Key mechanism:

- Header Name: `X-API-Key`
- Unauthorized Access → `403 Forbidden`
- Authorized Access → `200 OK`

### ✅ Example API Key

hive_mind_2026


---

## 📡 API Endpoints

| Method | Endpoint        | Description              | Security |
|--------|----------------|--------------------------|----------|
| POST   | `/patients/`   | Create new patient       | 🔐 Yes   |
| GET    | `/patients/`   | Get all patients         | 🔐 Yes   |

---

## ▶️ Run Locally

### 1. Clone Repository
```bash
git clone https://github.com/your-username/secured-fastapi-patient-api.git
cd secured-fastapi-patient-api
2. Create Virtual Environment
python -m venv venv
venv\Scripts\activate
3. Install Dependencies
pip install -r requirements.txt
4. Create .env File
SECRET_API_KEY=hive_mind_2026
5. Run Server
uvicorn main:app --reload
6. Open Swagger UI
http://127.0.0.1:8000/docs
🧪 Testing the Security Layer
❌ Without API Key
Try accessing /patients/
Response:
403 Forbidden: Invalid API Key
✅ With API Key
Click Authorize (🔒) in Swagger UI
Enter:
X-API-Key: hive_mind_2026
Execute request → 200 OK
☁️ Deployment (Render)
Connected via GitHub (Auto Deploy enabled)
Environment variables configured securely
Live API accessible via public URL
📸 Portfolio Highlights
🔴 Blocked unauthorized access (403 response)
🟢 Authorized access via Swagger UI (padlock authentication)
📊 Clean API structure with secure data handling
🧠 Key Learnings
Implementing API security using FastAPI dependencies
Managing sensitive data using environment variables
Structuring scalable backend systems
Deploying production-ready APIs on cloud platforms
📌 Future Improvements
🔑 JWT Authentication (Advanced Security)
🐳 Docker Containerization
🗃️ PostgreSQL Integration
📊 Admin Dashboard (Frontend Integration)
👩‍💻 Author

Wajiha Arshad
Data Scientist | Backend Developer

💼 Upwork: (https://www.upwork.com/freelancers/~018dbed5d678833c09?viewMode=1)

⭐ Project Value

This project demonstrates:

Real-world backend security implementation
Production-level API architecture
Cloud deployment workflow
Client-ready, scalable system design
