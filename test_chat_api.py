import sys
import os
import asyncio
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from app.services.chat_service import ChatService
from app.schemas.chat import ChatRequest
from app.core.database import SessionLocal

async def test_chat_api():
    db = SessionLocal()
    chat_service = ChatService(db)
    
    print("Testing ChatService with RAG...")
    print("=" * 50)
    
    try:
        request = ChatRequest(message='刑事责任年龄', conversation_id=None)
        response = await chat_service.process_message(1, request)
        
        print(f"\nResponse ID: {response.id}")
        print(f"Content: {response.content[:200]}...")
        print(f"Metadata: {response.metadata}")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    
    db.close()

if __name__ == '__main__':
    asyncio.run(test_chat_api())
