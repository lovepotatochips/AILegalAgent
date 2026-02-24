# 导入类型提示，用于类型注解
from typing import Generator, Optional
# 导入FastAPI相关模块
from fastapi import Depends, HTTPException, status
# 导入OAuth2密码Bearer认证方案，用于JWT令牌认证
from fastapi.security import OAuth2PasswordBearer
# 导入SQLAlchemy的Session类型，用于数据库会话类型注解
from sqlalchemy.orm import Session
# 导入数据库会话依赖函数
from app.core.database import get_db
# 导入令牌解码函数
from app.core.security import decode_access_token
# 导入用户模型
from app.models.user import User


# 创建OAuth2密码Bearer认证方案
# tokenUrl：获取令牌的URL路径，用户登录时返回令牌
# 当请求头中包含Bearer token时，会自动提取token
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")


# 获取当前用户函数
# 这是一个FastAPI依赖注入函数，用于从JWT令牌中获取当前登录用户
# @param db: 数据库会话，通过依赖注入自动获取
# @param token: JWT令牌，通过oauth2_scheme从请求头中自动提取
# @return: 返回当前登录的用户对象
# @raise HTTPException: 如果令牌无效或用户不存在，抛出401未授权异常
def get_current_user(
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme)
) -> User:
    # 创建认证异常对象，当认证失败时抛出
    # 状态码401表示未授权
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="无法验证凭证",  # 错误提示信息
        # WWW-Authenticate响应头，告诉客户端需要Bearer类型的认证
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    # 解码JWT令牌，获取payload数据
    payload = decode_access_token(token)
    # 如果解码失败（令牌无效或过期），抛出认证异常
    if payload is None:
        raise credentials_exception
    
    # 从payload中获取用户ID
    # "sub"是JWT标准字段，通常用于存储用户标识（subject）
    user_id: Optional[str] = payload.get("sub")
    # 如果payload中没有用户ID，抛出认证异常
    if user_id is None:
        raise credentials_exception
    
    # 从数据库查询用户
    # 根据用户ID查询用户信息
    user = db.query(User).filter(User.id == int(user_id)).first()
    # 如果用户不存在，抛出认证异常
    if user is None:
        raise credentials_exception
    
    # 返回当前用户对象
    return user


# 获取当前激活用户函数
# 这是一个依赖注入函数，用于确保当前用户是激活状态
# @param current_user: 当前用户对象，通过get_current_user依赖获取
# @return: 返回激活的用户对象
# @raise HTTPException: 如果用户未激活，抛出400错误
def get_current_active_user(current_user: User = Depends(get_current_user)) -> User:
    # 检查用户是否激活
    if not current_user.is_active:
        # 如果用户未激活，抛出异常
        raise HTTPException(status_code=400, detail="用户未激活")
    # 返回激活的用户
    return current_user
