# 导入SQLAlchemy的列类型和外键
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
# 导入SQLAlchemy的函数模块
from sqlalchemy.sql import func
# 导入ORM模型基类
from app.core.database import Base


# 收藏模型类
# 用于存储用户收藏的法律知识、文书、案例等内容
class Favorite(Base):
    # 指定数据库表名为favorites
    __tablename__ = "favorites"

    # 收藏ID，主键，自增
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 用户ID，外键关联到users表
    # 每个收藏必须属于某个用户
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # 收藏项类型，不能为空
    # 指定收藏的内容类型，如：knowledge（知识）、document（文书）、case（案例）等
    item_type = Column(String(50), nullable=False)
    
    # 收藏项ID，不能为空
    # 被收藏对象在对应表中的ID
    # 结合item_type可以唯一确定一个收藏对象
    item_id = Column(Integer, nullable=False)
    
    # 收藏项名称，可以为空
    # 被收藏对象的名称，用于显示
    item_name = Column(String(200), nullable=True)
    
    # 分类，可以为空
    # 用户自定义的收藏分类，便于管理
    category = Column(String(50), nullable=True)
    
    # 收藏时间，自动设置为当前时间
    created_at = Column(DateTime(timezone=True), server_default=func.now())
