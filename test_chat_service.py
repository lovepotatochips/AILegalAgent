import sys
import os
import asyncio
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from app.services.chat_service import ChatService
from app.core.database import SessionLocal

async def test_chat_service():
    db = SessionLocal()
    chat_service = ChatService(db)
    
    print("Testing chat service with RAG...")
    print("=" * 50)
    
    try:
        from app.schemas.chat import ChatRequest
        from app.models.user import User
        
        user = db.query(User).filter(User.username == 'admin').first()
        if not user:
            print("Admin user not found!")
        else:
            print(f"Testing with user: {user.username}")
            request = ChatRequest(message='刑事责任年龄', conversation_id=None)
            response = await chat_service.process_message(user.id, request)
            print(f"Response: {response.content}")
            print(f"Metadata: {response.message_metadata}")
            
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    
    db.close()

if __name__ == '__main__':
    asyncio.run(test_chat_service())
