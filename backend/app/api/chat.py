# 导入FastAPI的APIRouter、Depends和HTTPException
from fastapi import APIRouter, Depends, HTTPException
# 导入Session类型，用于数据库会话
from sqlalchemy.orm import Session
# 导入List类型，用于类型提示
from typing import List
# 导入logging日志模块
import logging
# 导入数据库会话依赖函数
from app.core.database import get_db
# 导入获取当前激活用户的依赖函数
from app.core.deps import get_current_active_user
# 导入用户、对话和消息模型
from app.models.user import User
from app.models.conversation import Conversation, Message, MessageType
# 导入聊天相关的数据模型
from app.schemas.chat import ChatRequest, ChatResponse, ConversationResponse, MessageResponse
# 导入聊天服务
from app.services.chat_service import ChatService

# 创建日志记录器
logger = logging.getLogger(__name__)

# 创建API路由器
# 用于组织聊天相关的所有API端点
router = APIRouter()


# 发送消息API端点
# POST请求到/api/chat/send
# @param request: 聊天请求，包含消息内容和对话ID
# @param db: 数据库会话，通过依赖注入自动获取
# @param current_user: 当前登录用户，通过依赖注入自动获取
# @return: 返回AI的响应消息
@router.post("/send", response_model=ChatResponse)
async def send_message(
    request: ChatRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    # 记录收到的聊天请求
    logger.info(f"Received chat request from user {current_user.id}: {request.message}")
    # 创建聊天服务实例
    chat_service = ChatService(db)
    # 处理消息，生成AI响应
    response = await chat_service.process_message(current_user.id, request)
    # 记录生成的响应（前100个字符）
    logger.info(f"Generated response: {response.content[:100] if response else 'No response'}")
    # 返回响应
    return response


# 获取对话列表API端点
# GET请求到/api/chat/conversations
# @param skip: 跳过的记录数，用于分页，默认为0
# @param limit: 返回的记录数，用于分页，默认为20
# @param db: 数据库会话，通过依赖注入自动获取
# @param current_user: 当前登录用户，通过依赖注入自动获取
# @return: 返回用户的对话列表
@router.get("/conversations", response_model=List[ConversationResponse])
async def get_conversations(
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    # 查询当前用户的活跃对话
    # 过滤条件：用户ID匹配且对话状态为活跃（is_active=1）
    # 按更新时间降序排列（最新的在前）
    # 支持分页（skip跳过多少条，limit返回多少条）
    conversations = db.query(Conversation).filter(
        Conversation.user_id == current_user.id,
        Conversation.is_active == 1
    ).order_by(Conversation.updated_at.desc()).offset(skip).limit(limit).all()
    # 返回对话列表
    return conversations


# 获取对话消息列表API端点
# GET请求到/api/chat/conversations/{conversation_id}/messages
# @param conversation_id: 对话ID，路径参数
# @param db: 数据库会话，通过依赖注入自动获取
# @param current_user: 当前登录用户，通过依赖注入自动获取
# @return: 返回对话的所有消息
@router.get("/conversations/{conversation_id}/messages", response_model=List[MessageResponse])
async def get_messages(
    conversation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    # 查询对话，验证对话是否存在且属于当前用户
    conversation = db.query(Conversation).filter(
        Conversation.id == conversation_id,
        Conversation.user_id == current_user.id
    ).first()
    
    # 如果对话不存在，抛出404异常
    if not conversation:
        raise HTTPException(status_code=404, detail="对话不存在")
    
    # 查询对话的所有消息
    # 按创建时间升序排列（最早的在前）
    messages = db.query(Message).filter(
        Message.conversation_id == conversation_id
    ).order_by(Message.created_at.asc()).all()
    
    # 返回消息列表
    return messages


# 删除对话API端点
# DELETE请求到/api/chat/conversations/{conversation_id}
# @param conversation_id: 对话ID，路径参数
# @param db: 数据库会话，通过依赖注入自动获取
# @param current_user: 当前登录用户，通过依赖注入自动获取
# @return: 返回删除成功消息
@router.delete("/conversations/{conversation_id}")
async def delete_conversation(
    conversation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    # 查询对话，验证对话是否存在且属于当前用户
    conversation = db.query(Conversation).filter(
        Conversation.id == conversation_id,
        Conversation.user_id == current_user.id
    ).first()
    
    # 如果对话不存在，抛出404异常
    if not conversation:
        raise HTTPException(status_code=404, detail="对话不存在")
    
    # 软删除对话：将is_active设置为0
    # 不真正删除数据，只是标记为不活跃
    conversation.is_active = 0
    # 提交事务，保存更改
    db.commit()
    
    # 返回成功消息
    return {"message": "对话已删除"}
