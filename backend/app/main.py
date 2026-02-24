# 导入FastAPI框架，用于创建Web应用
from fastapi import FastAPI
# 导入CORS中间件，用于处理跨域请求
from fastapi.middleware.cors import CORSMiddleware
# 导入应用配置
from app.core.config import settings
# 导入数据库初始化函数
from app.core.database import init_db
# 导入各个API路由模块
from app.api import auth, chat, knowledge, consultation, document, compliance, tools, knowledge_base


# 创建FastAPI应用实例
# 这是整个应用的入口，配置应用的基本信息
app = FastAPI(
    title=settings.APP_NAME,              # 应用名称：AI法律助手
    version=settings.APP_VERSION,         # 应用版本号：1.0.0
    description="AI法律助手API",         # 应用描述
    docs_url="/docs",                     # Swagger UI文档地址
    redoc_url="/redoc",                  # ReDoc文档地址
)

# 添加CORS中间件
# 允许前端应用跨域访问后端API
app.add_middleware(
    CORSMiddleware,
    # 允许的源地址列表，从配置文件读取
    # 包括localhost:3000、localhost:8080等开发环境地址
    allow_origins=settings.CORS_ORIGINS,
    # 允许携带凭证（如Cookie）
    allow_credentials=True,
    # 允许所有HTTP方法（GET、POST、PUT、DELETE等）
    allow_methods=["*"],
    # 允许所有请求头
    allow_headers=["*"],
)

# 注册认证相关API路由
# 前缀为/api/auth，标签为"认证"
app.include_router(auth.router, prefix="/api/auth", tags=["认证"])

# 注册AI对话API路由
# 前缀为/api/chat，标签为"AI对话"
app.include_router(chat.router, prefix="/api/chat", tags=["AI对话"])

# 注册法律知识API路由
# 前缀为/api/knowledge，标签为"法律知识"
app.include_router(knowledge.router, prefix="/api/knowledge", tags=["法律知识"])

# 注册法律咨询API路由
# 前缀为/api/consultation，标签为"法律咨询"
app.include_router(consultation.router, prefix="/api/consultation", tags=["法律咨询"])

# 注册法律文书API路由
# 前缀为/api/document，标签为"法律文书"
app.include_router(document.router, prefix="/api/document", tags=["法律文书"])

# 注册合规审核API路由
# 前缀为/api/compliance，标签为"合规审核"
app.include_router(compliance.router, prefix="/api/compliance", tags=["合规审核"])

# 注册辅助工具API路由
# 前缀为/api/tools，标签为"辅助工具"
app.include_router(tools.router, prefix="/api/tools", tags=["辅助工具"])

# 注册知识库管理API路由
# 前缀为/api/knowledge-base，标签为"知识库管理"
app.include_router(knowledge_base.router, prefix="/api/knowledge-base", tags=["知识库管理"])


# 应用启动事件处理函数
# 当应用启动时自动执行
@app.on_event("startup")
async def startup_event():
    # 初始化数据库，创建所有数据表
    init_db()


# 根路径处理函数
# 访问 http://localhost:8000/ 时调用
@app.get("/")
async def root():
    # 返回应用基本信息
    return {
        "message": "AI法律助手API",  # 欢迎消息
        "version": settings.APP_VERSION,  # 应用版本
        "status": "running"              # 运行状态
    }


# 健康检查处理函数
# 用于监控应用是否正常运行
@app.get("/health")
async def health_check():
    # 返回健康状态
    return {"status": "healthy"}
