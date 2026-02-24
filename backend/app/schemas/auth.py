# 导入Pydantic的BaseModel、EmailStr和Field，用于数据验证和类型定义
from pydantic import BaseModel, EmailStr, Field
# 导入Optional类型提示，用于可选字段
from typing import Optional


# 用户注册请求模型
# 用于接收用户注册时的输入数据
class UserRegister(BaseModel):
    # 用户名，必填，最小3个字符，最大50个字符
    # Field(...)表示必填字段
    username: str = Field(..., min_length=3, max_length=50)
    
    # 电子邮箱，必填，使用EmailStr进行邮箱格式验证
    email: EmailStr
    
    # 密码，必填，最小6个字符
    password: str = Field(..., min_length=6)
    
    # 手机号码，可选
    phone: Optional[str] = None
    
    # 昵称，可选
    nickname: Optional[str] = None
    
    # 用户类型，默认为"individual"（个人用户）
    user_type: str = "individual"


# 用户登录请求模型
# 用于接收用户登录时的输入数据
class UserLogin(BaseModel):
    # 用户名，必填
    # 可以是用户名或邮箱
    username: str
    
    # 密码，必填
    password: str


# 用户响应模型
# 用于返回用户信息给前端
class UserResponse(BaseModel):
    # 用户ID
    id: int
    
    # 用户名
    username: str
    
    # 电子邮箱
    email: str
    
    # 手机号码
    phone: Optional[str]
    
    # 昵称
    nickname: Optional[str]
    
    # 头像URL
    avatar: Optional[str]
    
    # 账户是否激活
    is_active: bool
    
    # 邮箱是否已验证
    is_verified: bool
    
    # 用户类型
    user_type: str

    # Pydantic配置类
    class Config:
        # from_attributes=True：允许从ORM对象创建Pydantic模型
        # 这样可以直接从数据库模型返回数据
        from_attributes = True


# Token响应模型
# 用于返回JWT令牌给前端
class Token(BaseModel):
    # 访问令牌字符串
    access_token: str
    
    # 令牌类型，默认为"bearer"
    # Bearer是HTTP认证的一种方式
    token_type: str = "bearer"
