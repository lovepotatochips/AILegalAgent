import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

if __name__ == '__main__':
    try:
        import uvicorn
        uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=False)
    except ImportError:
        print("请先安装依赖: pip install -r requirements.txt")
        sys.exit(1)
