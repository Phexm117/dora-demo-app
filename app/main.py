
from fastapi import FastAPI

# สร้างแอปพลิเคชัน FastAPI
app = FastAPI(
    title="DORA Demo App",
    description="Sample application for DORA Metrics",
    version="1.0.0"
)

# หน้าแรกของ API
@app.get("/")
def home():
    return {
        "message": "Welcome to DORA Demo App"
    }

# ตรวจสอบสถานะของระบบ
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# ตัวอย่างข้อมูลรายการงาน
tasks = [
    {
        "id": 1,
        "title": "Learn Python",
        "completed": False
    },
    {
        "id": 2,
        "title": "Learn Git",
        "completed": True
    }
]


# แสดงรายการงานทั้งหมด
@app.get("/tasks")
def get_tasks():
    return {
        "tasks": tasks
    }
