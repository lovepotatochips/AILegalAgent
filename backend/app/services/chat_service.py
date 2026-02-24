# 导入Session类型，用于数据库会话
from sqlalchemy.orm import Session
# 导入对话和消息相关的数据模型
from app.models.conversation import Conversation, Message, MessageType
# 导入聊天相关的数据模型
from app.schemas.chat import ChatRequest, ChatResponse
# 导入RAG服务，用于生成AI响应
from app.services.rag_service import RAGService
# 导入datetime类型，用于时间处理
from datetime import datetime
# 导入json模块，用于JSON序列化
import json


# 聊天服务类
# 处理用户与AI的对话功能
class ChatService:
    def __init__(self, db: Session):
        # 保存数据库会话，用于后续的数据库操作
        self.db = db
        # 初始化RAG服务，用于生成AI响应
        self.rag_service = RAGService(db)

    # 处理用户消息方法
    # 保存用户消息并生成AI响应
    # @param user_id: 用户ID
    # @param request: 聊天请求，包含消息内容和对话ID
    # @return: 返回AI响应消息
    async def process_message(self, user_id: int, request: ChatRequest) -> ChatResponse:
        // 获取或创建对话
        conversation = self._get_or_create_conversation(user_id, request.conversation_id)
        
        // 创建用户消息对象
        user_message = Message(
            conversation_id=conversation.id,    // 关联到对话
            message_type=MessageType.USER,      // 消息类型为用户
            content=request.message              // 消息内容
        )
        // 将用户消息添加到数据库
        self.db.add(user_message)
        // 提交事务，保存用户消息
        self.db.commit()
        
        // 生成AI响应
        response = await self._generate_response(request.message, conversation.id, user_id)
        
        // 创建AI助手消息对象
        assistant_message = Message(
            conversation_id=conversation.id,               // 关联到对话
            message_type=MessageType.ASSISTANT,           // 消息类型为助手
            content=response["content"],                    // AI响应内容
            message_metadata=json.dumps(response.get("metadata", {}))  // 元数据，转为JSON字符串
        )
        // 将助手消息添加到数据库
        self.db.add(assistant_message)
        // 提交事务，保存助手消息
        self.db.commit()
        // 刷新助手消息对象，获取数据库生成的ID
        self.db.refresh(assistant_message)
        
        // 更新对话的最后更新时间
        conversation.updated_at = datetime.utcnow()
        // 提交事务，保存更新时间
        self.db.commit()
        
        // 返回ChatResponse对象
        return ChatResponse(
            id=assistant_message.id,                                    // 消息ID
            conversation_id=assistant_message.conversation_id,               // 对话ID
            message_type=assistant_message.message_type.value,               // 消息类型
            content=assistant_message.content,                            // 消息内容
            metadata=assistant_message.message_metadata,                     // 消息元数据
            created_at=assistant_message.created_at                        // 创建时间
        )

    // 获取或创建对话方法
    // 如果提供了对话ID且存在，则返回该对话；否则创建新对话
    // @param user_id: 用户ID
    // @param conversation_id: 对话ID，可选
    // @return: 返回对话对象
    def _get_or_create_conversation(self, user_id: int, conversation_id: int = None) -> Conversation:
        // 如果提供了对话ID
        if conversation_id:
            // 查询该对话是否属于该用户
            conversation = self.db.query(Conversation).filter(
                Conversation.id == conversation_id,
                Conversation.user_id == user_id
            ).first()
            // 如果对话存在，返回该对话
            if conversation:
                return conversation
        
        // 创建新对话
        conversation = Conversation(
            user_id=user_id,        // 用户ID
            title="新对话",          // 对话标题
            context=""              // 对话上下文
        )
        // 将新对话添加到数据库
        self.db.add(conversation)
        // 提交事务，保存新对话
        self.db.commit()
        // 刷新对话对象，获取数据库生成的ID
        self.db.refresh(conversation)
        
        // 返回新创建的对话
        return conversation

    // 生成AI响应方法
    // 调用RAG服务生成对用户消息的响应
    // @param message: 用户消息
    // @param conversation_id: 对话ID
    // @param user_id: 用户ID
    // @return: 返回包含响应内容和元数据的字典
    async def _generate_response(self, message: str, conversation_id: int, user_id: int) -> dict:
        // 调用RAG服务生成响应
        return await self.rag_service.generate_response(message)
