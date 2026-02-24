import sys
import os
import asyncio
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from app.services.rag_service import RAGService
from app.core.database import SessionLocal

async def test_rag_service():
    db = SessionLocal()
    rag_service = RAGService(db)
    
    print("Testing RAG service directly...")
    print("=" * 50)
    
    try:
        response = await rag_service.generate_response("刑事责任年龄")
        print(f"Response: {response}")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    
    db.close()

if __name__ == '__main__':
    asyncio.run(test_rag_service())
