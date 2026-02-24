# 导入Pydantic的BaseModel和Field，用于数据验证和类型定义
from pydantic import BaseModel, Field
# 导入Optional类型提示，用于可选字段
from typing import Optional
# 导入datetime类型，用于时间字段
from datetime import datetime


# 聊天请求模型
# 用于接收用户发送的聊天消息
class ChatRequest(BaseModel):
    # 消息内容，必填
    # 用户输入的文本消息
    message: str
    
    # 对话ID，可选
    # 如果指定则继续现有对话，否则创建新对话
    conversation_id: Optional[int] = None
    
    # 模式，默认为"text"
    # text：文本模式，voice：语音模式等
    mode: str = "text"


# 聊天响应模型
# 用于返回AI的回复消息
class ChatResponse(BaseModel):
    # 消息ID
    id: int
    
    # 对话ID
    conversation_id: int
    
    # 消息类型
    # user：用户消息，assistant：AI回复，system：系统消息
    message_type: str
    
    # 消息内容
    content: str
    
    # 消息元数据，可选
    # 使用alias将字段名映射到数据库的message_metadata字段
    metadata: Optional[str] = Field(default=None, alias='message_metadata')
    
    # 消息创建时间
    created_at: datetime

    # Pydantic配置类
    class Config:
        # from_attributes=True：允许从ORM对象创建Pydantic模型
        from_attributes = True
        # populate_by_name=True：允许使用字段别名填充数据
        populate_by_name = True


# 对话响应模型
# 用于返回对话的基本信息
class ConversationResponse(BaseModel):
    # 对话ID
    id: int
    
    # 对话标题，可选
    # 用于在对话列表中显示
    title: Optional[str]
    
    # 对话上下文，可选
    # 用于保持对话的连贯性
    context: Optional[str]
    
    # 对话创建时间
    created_at: datetime
    
    # 对话更新时间
    updated_at: datetime

    # Pydantic配置类
    class Config:
        # from_attributes=True：允许从ORM对象创建Pydantic模型
        from_attributes = True


# 消息响应模型
# 用于返回消息的详细信息
class MessageResponse(BaseModel):
    # 消息ID
    id: int
    
    # 消息类型
    message_type: str
    
    # 消息内容
    content: str
    
    # 消息元数据，可选
    # 使用alias将字段名映射到数据库的message_metadata字段
    metadata: Optional[str] = Field(default=None, alias='message_metadata')
    
    # 消息创建时间
    created_at: datetime

    # Pydantic配置类
    class Config:
        # from_attributes=True：允许从ORM对象创建Pydantic模型
        from_attributes = True
        # populate_by_name=True：允许使用字段别名填充数据
        populate_by_name = True
