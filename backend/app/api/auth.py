# 导入FastAPI的APIRouter，用于创建路由组
from fastapi import APIRouter, Depends, HTTPException, status
# 导入OAuth2密码请求表单，用于登录时的表单数据
from fastapi.security import OAuth2PasswordRequestForm
# 导入Session类型，用于数据库会话
from sqlalchemy.orm import Session
# 导入数据库会话依赖函数
from app.core.database import get_db
# 导入获取当前激活用户的依赖函数
from app.core.deps import get_current_active_user
# 导入安全相关函数
from app.core.security import verify_password, get_password_hash, create_access_token
# 导入用户模型
from app.models.user import User
# 导入认证相关的数据模型
from app.schemas.auth import UserRegister, UserLogin, UserResponse, Token


# 创建API路由器
# 用于组织认证相关的所有API端点
router = APIRouter()


# 用户注册API端点
# POST请求到/api/auth/register
# @param user_data: 用户注册信息（用户名、邮箱、密码等）
# @param db: 数据库会话，通过依赖注入自动获取
# @return: 返回创建的用户信息
# @raise HTTPException: 如果用户名或邮箱已存在，抛出400错误
@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserRegister, db: Session = Depends(get_db)):
    # 查询数据库，检查用户名或邮箱是否已存在
    # 使用或运算符(|)组合两个条件
    existing_user = db.query(User).filter(
        (User.username == user_data.username) | (User.email == user_data.email)
    ).first()
    
    # 如果用户已存在，抛出异常
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="用户名或邮箱已存在"
        )
    
    # 对用户密码进行哈希加密
    # 不存储明文密码，提高安全性
    hashed_password = get_password_hash(user_data.password)
    
    # 创建新用户对象
    # 将用户输入的数据映射到数据库模型
    new_user = User(
        username=user_data.username,
        email=user_data.email,
        phone=user_data.phone,
        hashed_password=hashed_password,
        nickname=user_data.nickname,
        user_type=user_data.user_type
    )
    
    # 将新用户添加到数据库会话
    db.add(new_user)
    # 提交事务，将更改保存到数据库
    db.commit()
    # 刷新用户对象，获取数据库生成的ID
    db.refresh(new_user)
    
    # 返回创建的用户信息
    return new_user


# 用户登录API端点
# POST请求到/api/auth/login
# @param form_data: OAuth2表单数据（username和password）
# @param db: 数据库会话，通过依赖注入自动获取
# @return: 返回访问令牌
# @raise HTTPException: 如果用户名或密码错误，抛出401错误
@router.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # 查询用户，根据用户名查找
    user = db.query(User).filter(User.username == form_data.username).first()
    
    # 验证用户是否存在以及密码是否正确
    if not user or not verify_password(form_data.password, user.hashed_password):
        # 用户不存在或密码错误，抛出401未授权异常
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",
            # 添加WWW-Authenticate响应头，告知客户端需要Bearer认证
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 检查用户账户是否已激活
    if not user.is_active:
        # 账户未激活，抛出400错误
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="账户未激活"
        )
    
    # 生成JWT访问令牌
    # 将用户ID编码到令牌中
    access_token = create_access_token(data={"sub": str(user.id)})
    
    # 返回访问令牌和令牌类型
    return {"access_token": access_token, "token_type": "bearer"}


# 获取当前用户信息API端点
# GET请求到/api/auth/me
# @param current_user: 当前登录用户，通过依赖注入自动获取
# @return: 返回当前用户的信息
@router.get("/me", response_model=UserResponse)
async def get_current_user_info(current_user: User = Depends(get_current_active_user)):
    # 直接返回当前用户对象
    # Pydantic会自动将其转换为响应模型
    return current_user
