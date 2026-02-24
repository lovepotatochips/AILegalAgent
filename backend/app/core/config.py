# 导入Pydantic设置基类，用于配置管理
from pydantic_settings import BaseSettings
# 导入字段验证器，用于对配置字段进行验证和转换
from pydantic import field_validator
# 导入类型提示
from typing import List, Union


# 应用配置类，继承自Pydantic的BaseSettings
# 这个类集中管理应用程序的所有配置项
class Settings(BaseSettings):
    # 应用名称，用于API文档和标识
    APP_NAME: str = "AI法律助手"
    # 应用版本号，用于版本管理
    APP_VERSION: str = "1.0.0"
    # 调试模式开关，True时显示详细错误信息
    DEBUG: bool = True

    # MySQL数据库根密码，用于Docker环境
    MYSQL_ROOT_PASSWORD: str = ""
    # MySQL数据库主机地址
    MYSQL_HOST: str = "localhost"
    # MySQL数据库端口号，默认为3306
    MYSQL_PORT: int = 3306
    # MySQL数据库用户名
    MYSQL_USER: str = "ailegalagent"
    # MySQL数据库密码
    MYSQL_PASSWORD: str = "ailegalagent123"
    # MySQL数据库名称
    MYSQL_DATABASE: str = "ailegalagent"

    # 是否使用SQLite数据库，True表示使用SQLite，False使用MySQL
    USE_SQLITE: bool = True
    # SQLite数据库文件路径
    SQLITE_PATH: str = "./ailegalagent.db"

    # 数据库连接URL属性，根据USE_SQLITE配置动态生成数据库连接字符串
    @property
    def DATABASE_URL(self) -> str:
        # 如果使用SQLite，返回SQLite连接字符串
        if self.USE_SQLITE:
            return f"sqlite:///{self.SQLITE_PATH}"
        # 否则返回MySQL连接字符串，格式为mysql+pymysql://用户名:密码@主机:端口/数据库
        return f"mysql+pymysql://{self.MYSQL_USER}:{self.MYSQL_PASSWORD}@{self.MYSQL_HOST}:{self.MYSQL_PORT}/{self.MYSQL_DATABASE}"

    # JWT令牌的密钥，用于加密和解密令牌
    # 生产环境必须修改为随机生成的密钥
    SECRET_KEY: str = "your-secret-key-here-change-in-production"
    # JWT加密算法，HS256是对称加密算法
    ALGORITHM: str = "HS256"
    # 访问令牌过期时间，单位为分钟，默认30分钟
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # 跨域资源共享（CORS）允许的源地址列表
    # 这些地址可以跨域访问API
    CORS_ORIGINS: Union[str, List[str]] = [
        "http://localhost:3000",    # 开发环境前端地址
        "http://localhost:8080",    # 另一个可能的前端端口
        "http://127.0.0.1:3000",   # 本地回环地址
        "http://127.0.0.1:8080",   # 本地回环地址
    ]

    # CORS源地址字段验证器，用于将字符串格式的CORS源转换为列表
    # 支持从环境变量读取逗号分隔的字符串
    @field_validator('CORS_ORIGINS', mode='before')
    @classmethod
    def parse_cors_origins(cls, v):
        # 如果输入是字符串，按逗号分割并去除空格
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(',') if origin.strip()]
        # 如果已经是列表，直接返回
        return v

    # 最大文件上传大小，默认为10MB（10485760字节）
    MAX_UPLOAD_SIZE: int = 10485760
    # 文件上传目录，用于存储用户上传的文件
    UPLOAD_DIR: str = "./uploads"

    # Redis缓存服务器主机地址
    REDIS_HOST: str = "localhost"
    # Redis服务器端口号，默认为6379
    REDIS_PORT: int = 6379
    # Redis数据库编号，默认为0
    REDIS_DB: int = 0

    # AI API密钥，用于调用OpenAI或其他AI服务
    AI_API_KEY: str = ""
    # AI API基础地址，默认使用OpenAI的API地址
    AI_API_BASE: str = "https://api.openai.com/v1"
    # AI模型名称，默认使用GPT-4
    AI_MODEL: str = "gpt-4"

    # Pydantic配置类
    class Config:
        # 环境变量文件名，用于从.env文件读取配置
        env_file = ".env"
        # 字段名区分大小写
        case_sensitive = True


# 创建全局配置实例，整个应用通过这个实例访问配置
settings = Settings()
