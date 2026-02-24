# 导入SQLAlchemy的列类型，包括外键和枚举
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum
# 导入SQLAlchemy的函数模块
from sqlalchemy.sql import func
# 导入ORM模型基类
from app.core.database import Base
# 导入Python标准枚举模块
import enum


# 文书状态枚举
# 定义文书的四种状态，用于跟踪文书的处理进度
class DocumentStatus(enum.Enum):
    DRAFT = "draft"           # 草稿：用户创建但未完成
    GENERATED = "generated"   # 已生成：AI已根据模板生成内容
    OPTIMIZED = "optimized"   # 已优化：AI已提供优化建议
    COMPLETED = "completed"   # 已完成：文书已定稿


# 文书模板模型类
# 用于存储各种法律文书的模板，用户可以基于模板生成文书
class DocumentTemplate(Base):
    # 指定数据库表名为document_templates
    __tablename__ = "document_templates"

    # 模板ID，主键，自增
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 模板名称，不能为空
    # 如：借款合同、劳动合同、离婚协议书等
    name = Column(String(100), nullable=False)
    
    # 模板分类，不能为空，建立索引
    # 如：合同类、协议类、声明类等
    category = Column(String(50), nullable=False, index=True)
    
    # 模板子分类，可以为空
    # 如：合同类下的借款、劳动、租赁等
    subcategory = Column(String(50), nullable=True)
    
    # 模板描述，可以为空
    # 简要说明模板的用途和适用场景
    description = Column(Text, nullable=True)
    
    # 模板内容，不能为空
    # 存储文书的模板文本，包含占位符用于后续填充
    template_content = Column(Text, nullable=False)
    
    # 模板字段定义，可以为空
    # 存储JSON格式的字段定义，说明需要填充哪些信息
    fields = Column(Text, nullable=True)
    
    # 模板使用次数，默认为0
    # 统计该模板被使用的次数
    usage_count = Column(Integer, default=0)
    
    # 模板是否激活，默认为1（激活）
    # 1表示可用，0表示已下架或禁用
    is_active = Column(Integer, default=1)
    
    # 模板创建时间，自动设置为当前时间
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # 模板更新时间，每次更新记录时自动更新
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


# 文书模型类
# 用于存储用户生成的法律文书
class Document(Base):
    # 指定数据库表名为documents
    __tablename__ = "documents"

    # 文书ID，主键，自增
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 用户ID，外键关联到users表
    # 每个文书必须属于某个用户
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # 模板ID，外键关联到document_templates表，可以为空
    # 如果是基于模板生成的，记录使用的模板；自定义文书则为空
    template_id = Column(Integer, ForeignKey("document_templates.id"), nullable=True)
    
    # 文书类型，不能为空
    # 如：借款合同、劳动合同等
    document_type = Column(String(50), nullable=False)
    
    # 文书标题，不能为空
    # 用户自定义的文书名称
    title = Column(String(200), nullable=False)
    
    # 文书内容，不能为空
    # 存储文书的完整文本内容
    content = Column(Text, nullable=False)
    
    # 文书状态，枚举类型，默认为草稿
    # 使用DocumentStatus枚举：DRAFT、GENERATED、OPTIMIZED、COMPLETED
    status = Column(Enum(DocumentStatus), default=DocumentStatus.DRAFT)
    
    # 原始内容，可以为空
    # 保存优化前的原始文书内容，用于对比
    original_content = Column(Text, nullable=True)
    
    # 优化建议，可以为空
    # 存储AI提供的优化建议，可能包含多个建议项
    optimization_suggestions = Column(Text, nullable=True)
    
    # 文件路径，可以为空
    # 如果文书被导出为文件，记录文件存储路径
    file_path = Column(String(500), nullable=True)
    
    # 标签，可以为空
    # 存储文书的标签，便于分类和搜索
    tags = Column(String(500), nullable=True)
    
    # 文书创建时间，自动设置为当前时间
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # 文书更新时间，每次更新记录时自动更新
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
