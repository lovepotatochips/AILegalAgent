# 导入SQLAlchemy的列类型，包括外键和枚举
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum
# 导入SQLAlchemy的函数模块
from sqlalchemy.sql import func
# 导入关系模块，用于定义表之间的关系
from sqlalchemy.orm import relationship
# 导入ORM模型基类
from app.core.database import Base
# 导入Python标准枚举模块
import enum


# 消息类型枚举
# 定义对话中消息的三种类型
class MessageType(enum.Enum):
    USER = "user"           # 用户发送的消息
    ASSISTANT = "assistant" # AI助手回复的消息
    SYSTEM = "system"       # 系统消息（如提示、错误等）


# 对话模型类
# 用于存储用户的对话会话信息，一个用户可以有多个对话
class Conversation(Base):
    # 指定数据库表名为conversations
    __tablename__ = "conversations"

    # 对话ID，主键，自增
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 用户ID，外键关联到users表
    # ForeignKey("users.id")：引用users表的id字段
    # nullable=False：不能为空，每个对话必须属于某个用户
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # 对话标题，可以为空
    # 用于在对话列表中显示，通常从第一条消息提取
    title = Column(String(200), nullable=True)
    
    # 对话上下文，可以为空
    # 存储对话的上下文信息，用于AI多轮对话的连贯性
    context = Column(Text, nullable=True)
    
    # 对话是否激活，默认为1（激活）
    # 1表示激活，0表示已删除或归档
    is_active = Column(Integer, default=1)
    
    # 对话创建时间，自动设置为当前时间
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # 对话更新时间，每次更新记录时自动更新
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # 定义与User表的多对一关系
    # 一个对话属于一个用户
    # back_populates="conversations"：在User模型中也有对应的关系定义
    user = relationship("User", back_populates="conversations")
    
    # 定义与Message表的一对多关系
    # 一个对话包含多条消息
    # cascade="all, delete-orphan"：级联删除，删除对话时自动删除关联的消息
    messages = relationship("Message", back_populates="conversation", cascade="all, delete-orphan")


# 消息模型类
# 用于存储对话中的具体消息内容
class Message(Base):
    # 指定数据库表名为messages
    __tablename__ = "messages"

    # 消息ID，主键，自增
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 对话ID，外键关联到conversations表
    # 每条消息必须属于某个对话
    conversation_id = Column(Integer, ForeignKey("conversations.id"), nullable=False)
    
    # 消息类型，枚举类型，默认为用户消息
    # 使用MessageType枚举：USER、ASSISTANT、SYSTEM
    message_type = Column(Enum(MessageType), default=MessageType.USER)
    
    # 消息内容，不能为空
    # 存储用户或AI的文本内容
    content = Column(Text, nullable=False)
    
    # 消息元数据，可以为空
    # 存储额外的消息信息，如引用的法律条文、时间戳等
    message_metadata = Column(Text, nullable=True)
    
    # 消息创建时间，自动设置为当前时间
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # 定义与Conversation表的多对一关系
    # 一条消息属于一个对话
    # back_populates="messages"：在Conversation模型中也有对应的关系定义
    conversation = relationship("Conversation", back_populates="messages")
