# 导入日期时间相关模块，用于处理令牌过期时间
from datetime import datetime, timedelta
# 导入Optional类型提示，用于表示可选类型
from typing import Optional
# 导入JWT（JSON Web Token）相关模块，用于创建和解析令牌
from jose import JWTError, jwt
# 导入密码哈希上下文，用于密码加密和验证
from passlib.context import CryptContext
# 导入应用配置
from app.core.config import settings


# 创建密码加密上下文
# schemes=["bcrypt"]：使用bcrypt算法进行密码哈希，这是目前最安全的密码哈希算法之一
# deprecated="auto"：表示如果将来有新的推荐算法，会自动标记为过时
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# 验证密码函数
# 用于验证用户输入的明文密码是否与数据库中的哈希密码匹配
# @param plain_password: 用户输入的明文密码
# @param hashed_password: 数据库中存储的哈希密码
# @return: 如果密码匹配返回True，否则返回False
def verify_password(plain_password: str, hashed_password: str) -> bool:
    # 使用pwd_context的verify方法验证密码
    # bcrypt会自动处理盐值（salt），不需要额外处理
    return pwd_context.verify(plain_password, hashed_password)


# 获取密码哈希函数
# 用于将明文密码加密成哈希值存储到数据库
# @param password: 用户输入的明文密码
# @return: 返回加密后的密码哈希字符串
def get_password_hash(password: str) -> str:
    # 使用pwd_context的hash方法对密码进行哈希加密
    # bcrypt会自动生成随机盐值并包含在哈希结果中
    return pwd_context.hash(password)


# 创建访问令牌函数
# 用于生成JWT访问令牌，用于用户身份验证
# @param data: 要编码到令牌中的数据，通常包含用户ID等信息
# @param expires_delta: 可选参数，自定义令牌过期时间
# @return: 返回JWT令牌字符串
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    # 复制原始数据，避免修改原始字典
    to_encode = data.copy()
    # 如果传入了自定义过期时间，使用自定义时间
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    # 否则使用配置文件中的默认过期时间（30分钟）
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    # 将过期时间添加到要编码的数据中
    # "exp"是JWT的标准字段，表示令牌过期时间（Unix时间戳）
    to_encode.update({"exp": expire})
    # 使用JWT对数据进行编码，生成令牌
    # settings.SECRET_KEY：用于签名和验证的密钥
    # settings.ALGORITHM：使用的加密算法（HS256）
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


# 解码访问令牌函数
# 用于解析JWT令牌，提取其中的数据
# @param token: 要解码的JWT令牌字符串
# @return: 解码成功返回payload（令牌中包含的数据），失败返回None
def decode_access_token(token: str) -> Optional[dict]:
    try:
        # 使用JWT解码令牌
        # settings.SECRET_KEY：用于验证签名的密钥，必须与编码时使用的密钥相同
        # algorithms：允许的算法列表
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        # 返回解码后的数据（payload）
        return payload
    # 如果令牌无效、过期或签名不匹配，捕获JWTError异常
    except JWTError:
        # 返回None表示令牌解码失败
        return None
