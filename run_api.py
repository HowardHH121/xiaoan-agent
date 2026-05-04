# Run FastAPI Server
import sys
import os

# 设置环境 (使用相对路径，适配本地和云端)
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)
os.chdir(project_root)

# Render 环境变量支持
db_type = os.getenv("DB_TYPE", "sqlite")
os.environ["DB_TYPE"] = db_type

# 启动服务器
import uvicorn
from src.api.main import app

if __name__ == "__main__":
    print("=" * 50)
    print("Smart Medication Box API")
    print("=" * 50)
    print("Starting server...")
    print()
    print("API:    http://localhost:8000")
    print("Docs:   http://localhost:8000/docs")
    print()
    print("Press Ctrl+C to stop")
    print("=" * 50)
    
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", "8000")))