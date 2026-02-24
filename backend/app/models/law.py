# 导入SQLAlchemy的列类型和枚举
from sqlalchemy import Column, Integer, String, Text, DateTime, Enum
# 导入SQLAlchemy的函数模块
from sqlalchemy.sql import func
# 导入ORM模型基类
from app.core.database import Base
# 导入Python标准枚举模块
import enum


# 法律类型枚举
# 定义法律条文的分类类型
class LawType(enum.Enum):
    CIVIL = "civil"                     # 民法
    CRIMINAL = "criminal"               # 刑法
    ADMINISTRATIVE = "administrative"   # 行政法
    LABOR = "labor"                     # 劳动法
    COMMERCIAL = "commercial"           # 商法
    OTHER = "other"                     # 其他法律


# 法律条文模型类
# 用于存储各类法律的具体条文内容
class LawArticle(Base):
    # 指定数据库表名为law_articles
    __tablename__ = "law_articles"

    # 法律条文ID，主键，自增
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 法律名称，不能为空，建立索引
    # 如：民法典、劳动合同法等
    law_name = Column(String(100), nullable=False, index=True)
    
    # 法律类型，枚举类型，不能为空
    # 使用LawType枚举，方便按类型筛选
    law_type = Column(Enum(LawType), nullable=False)
    
    # 条文编号，不能为空
    # 如：第一条、第一百零一条等
    article_number = Column(String(50), nullable=False)
    
    # 条文标题，可以为空
    # 条文的简短描述
    title = Column(String(200), nullable=True)
    
    # 条文内容，不能为空
    # 法律条文的具体文字内容
    content = Column(Text, nullable=False)
    
    # 条文释义，可以为空
    # 对条文的官方或专业解释
    interpretation = Column(Text, nullable=True)
    
    # 适用场景，可以为空
    # 说明该条文适用的具体场景
    applicable_scenarios = Column(Text, nullable=True)
    
    # 标签，可以为空
    # 用于分类和检索的关键词
    tags = Column(String(500), nullable=True)
    
    # 是否已更新，默认为0（未更新）
    # 1表示该条文有最新版本
    is_updated = Column(Integer, default=0)
    
    # 版本号，可以为空
    # 法律的版本标识
    version = Column(String(20), nullable=True)
    
    # 生效日期，可以为空
    # 法律条文开始生效的日期
    effective_date = Column(DateTime(timezone=True), nullable=True)
    
    # 创建时间，自动设置为当前时间
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # 更新时间，每次更新记录时自动更新
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


# 法律案例模型类
# 用于存储真实的法律案例，供用户参考
class LegalCase(Base):
    # 指定数据库表名为legal_cases
    __tablename__ = "legal_cases"

    # 案例ID，主键，自增
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 案例名称，不能为空
    # 案件的简要名称
    case_name = Column(String(200), nullable=False)
    
    # 案例类型，不能为空，建立索引
    # 如：劳动纠纷、合同纠纷等
    case_type = Column(String(50), nullable=False, index=True)
    
    # 法院名称，可以为空
    # 审理该案件的法院
    court_name = Column(String(100), nullable=True)
    
    # 地区，可以为空
    # 案件发生的地区
    region = Column(String(50), nullable=True)
    
    # 案例摘要，不能为空
    # 案件的基本情况和经过
    case_summary = Column(Text, nullable=False)
    
    # 关键要点，可以为空
    # 案件的争议焦点和关键法律问题
    key_points = Column(Text, nullable=True)
    
    # 适用法律，可以为空
    # 案件引用的相关法律条文
    applicable_laws = Column(String(500), nullable=True)
    
    # 判决结果，可以为空
    # 法院的最终判决结果
    judgment_result = Column(String(100), nullable=True)
    
    # 判决日期，可以为空
    # 法院做出判决的日期
    judgment_date = Column(DateTime(timezone=True), nullable=True)
    
    # 案号，可以为空
    # 法院分配的案件编号
    case_number = Column(String(100), nullable=True)
    
    # 来源URL，可以为空
    # 案例原文的网页链接
    source_url = Column(String(500), nullable=True)
    
    # 标签，可以为空
    # 用于分类和检索的关键词
    tags = Column(String(500), nullable=True)
    
    # 创建时间，自动设置为当前时间
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# 法律知识模型类
# 用于存储法律常识、问答等知识内容
class LegalKnowledge(Base):
    # 指定数据库表名为legal_knowledge
    __tablename__ = "legal_knowledge"

    # 知识ID，主键，自增
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 分类，不能为空，建立索引
    # 知识的类别，如：劳动法常识、婚姻法常识等
    category = Column(String(50), nullable=False, index=True)
    
    # 标题，不能为空
    # 知识条目的标题
    title = Column(String(200), nullable=False)
    
    # 内容，不能为空
    # 知识的详细内容
    content = Column(Text, nullable=False)
    
    # 问题，可以为空
    # 如果是问答形式的知识，存储问题内容
    question = Column(String(300), nullable=True)
    
    # 答案，可以为空
    # 如果是问答形式的知识，存储答案内容
    answer = Column(Text, nullable=True)
    
    # 标签，可以为空
    # 用于分类和检索的关键词
    tags = Column(String(500), nullable=True)
    
    # 浏览次数，默认为0
    # 统计该知识条目的浏览次数
    view_count = Column(Integer, default=0)
    
    # 创建时间，自动设置为当前时间
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # 更新时间，每次更新记录时自动更新
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
