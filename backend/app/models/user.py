# 导入SQLAlchemy的列类型，用于定义数据库表字段
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
# 导入SQLAlchemy的函数模块，用于数据库函数
from sqlalchemy.sql import func
# 导入关系模块，用于定义表之间的关系
from sqlalchemy.orm import relationship
# 导入ORM模型基类
from app.core.database import Base


# 用户模型类
# 用于存储用户账户信息，继承自Base类
class User(Base):
    # 指定数据库表名为users
    __tablename__ = "users"

    # 用户ID，主键，自增
    # primary_key=True：设置为主键
    # index=True：创建索引，提高查询性能
    # autoincrement=True：自动递增
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 用户名，唯一，建立索引，不能为空
    # String(50)：最大长度50的字符串
    # unique=True：用户名必须唯一
    # index=True：建立索引，加快查询速度
    # nullable=False：不允许为空
    username = Column(String(50), unique=True, index=True, nullable=False)
    
    # 电子邮箱，唯一，建立索引，不能为空
    email = Column(String(100), unique=True, index=True, nullable=False)
    
    # 手机号码，唯一，建立索引，可以为空（可选）
    phone = Column(String(20), unique=True, index=True, nullable=True)
    
    # 密码哈希值，不能为空
    # 不存储明文密码，只存储加密后的哈希值
    hashed_password = Column(String(255), nullable=False)
    
    # 昵称，可以为空
    # 用户可以选择设置显示昵称
    nickname = Column(String(50), nullable=True)
    
    # 头像URL，可以为空
    # 存储用户头像图片的访问地址
    avatar = Column(String(255), nullable=True)
    
    # 账户是否激活，默认为True
    # False表示账户已被禁用或未激活
    is_active = Column(Boolean, default=True)
    
    # 邮箱是否已验证，默认为False
    # 用户注册后需要验证邮箱才能设为True
    is_verified = Column(Boolean, default=False)
    
    # 用户类型，默认为"individual"（个人用户）
    # 可选值：individual（个人）、enterprise（企业）、admin（管理员）
    user_type = Column(String(20), default="individual")
    
    # 用户偏好设置，可以为空
    # 存储JSON格式的用户个性化设置
    preferences = Column(Text, nullable=True)
    
    # 账户创建时间，自动设置为当前时间
    # server_default=func.now()：使用数据库服务器当前时间
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # 账户更新时间，更新记录时自动更新
    # onupdate=func.now()：每次更新记录时自动设置为当前时间
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # 最后登录时间，可以为空
    last_login = Column(DateTime(timezone=True), nullable=True)

    # 定义与Conversation（对话）表的一对多关系
    # 一个用户可以有多个对话
    # back_populates="user"：表示双向关系，在Conversation模型中也需要定义
    conversations = relationship("Conversation", back_populates="user")
