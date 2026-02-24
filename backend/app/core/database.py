# 导入SQLAlchemy的create_engine函数，用于创建数据库引擎
from sqlalchemy import create_engine
# 导入declarative_base函数，用于创建ORM模型的基类
from sqlalchemy.ext.declarative import declarative_base
# 导入sessionmaker函数，用于创建数据库会话工厂
from sqlalchemy.orm import sessionmaker
# 导入应用配置
from app.core.config import settings


# 根据配置选择使用SQLite还是MySQL数据库
if settings.USE_SQLITE:
    # 创建SQLite数据库引擎
    # SQLite不需要连接池，所以参数较少
    engine = create_engine(
        settings.DATABASE_URL,  # 数据库连接URL
        # SQLite特定参数：允许多线程访问同一个连接
        # 默认情况下SQLite不允许跨线程共享连接，需要禁用这个检查
        connect_args={"check_same_thread": False},
        # 调试模式下输出SQL语句到控制台
        echo=settings.DEBUG,
    )
else:
    # 创建MySQL数据库引擎
    # MySQL需要配置连接池来提高性能
    engine = create_engine(
        settings.DATABASE_URL,  # 数据库连接URL
        # 连接池预检测，每次从连接池获取连接时检测连接是否有效
        # 避免使用断开的连接导致错误
        pool_pre_ping=True,
        # 连接回收时间（秒），连接使用超过3600秒（1小时）后会被回收
        # 避免MySQL的wait_timeout导致连接失效
        pool_recycle=3600,
        # 连接池大小，保持10个活跃连接
        pool_size=10,
        # 最大溢出连接数，当连接池满时，可以额外创建20个连接
        max_overflow=20,
        # 调试模式下输出SQL语句到控制台
        echo=settings.DEBUG,
    )

# 创建数据库会话工厂
# autocommit=False：不自动提交事务，需要手动提交
# autoflush=False：不自动刷新会话，需要手动刷新
# bind=engine：绑定到之前创建的数据库引擎
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 创建ORM模型基类
# 所有的数据库模型类都应该继承自这个Base类
Base = declarative_base()


# 数据库会话依赖函数
# 这是FastAPI的依赖注入函数，用于在路由中获取数据库会话
def get_db():
    # 从会话工厂创建一个新的数据库会话
    db = SessionLocal()
    try:
        # 使用yield将数据库会话传递给调用方
        # 调用方使用完会话后，会自动执行finally块
        yield db
    finally:
        # 确保数据库会话被正确关闭，释放资源
        # 即使发生异常也会执行
        db.close()


# 初始化数据库函数
# 在应用启动时调用，用于创建所有数据表
def init_db():
    # 根据所有继承自Base的模型类，在数据库中创建对应的表
    # 如果表已存在则跳过，不会删除现有数据
    Base.metadata.create_all(bind=engine)
