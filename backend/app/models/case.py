# 导入SQLAlchemy的列类型，包括外键和枚举
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum
# 导入SQLAlchemy的函数模块
from sqlalchemy.sql import func
# 导入ORM模型基类
from app.core.database import Base
# 导入Python标准枚举模块
import enum


# 案件状态枚举
# 定义案件的处理状态
class CaseStatus(enum.Enum):
    PENDING = "pending"           # 待处理
    IN_PROGRESS = "in_progress"   # 进行中
    COMPLETED = "completed"       # 已完成
    CLOSED = "closed"            # 已结案


# 案件模型类
# 用于存储用户的法律案件信息
class Case(Base):
    # 指定数据库表名为cases
    __tablename__ = "cases"

    # 案件ID，主键，自增
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 用户ID，外键关联到users表
    # 每个案件必须属于某个用户
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # 案件类型，不能为空
    # 如：劳动纠纷、合同纠纷等
    case_type = Column(String(50), nullable=False)
    
    # 案件名称，不能为空
    # 案件的简要名称
    case_name = Column(String(200), nullable=False)
    
    # 案号，可以为空
    # 法院分配的案件编号
    case_number = Column(String(100), nullable=True)
    
    # 法院名称，可以为空
    # 审理该案件的法院
    court_name = Column(String(100), nullable=True)
    
    # 地区，可以为空
    # 案件发生的地区
    region = Column(String(50), nullable=True)
    
    # 案件描述，可以为空
    # 案件的详细情况说明
    description = Column(Text, nullable=True)
    
    # 案件状态，枚举类型，默认为待处理
    # 使用CaseStatus枚举：PENDING、IN_PROGRESS、COMPLETED、CLOSED
    status = Column(Enum(CaseStatus), default=CaseStatus.PENDING)
    
    # 策略，可以为空
    # AI提供的案件处理策略建议
    strategy = Column(Text, nullable=True)
    
    # 胜诉概率，可以为空
    # AI预测的案件胜诉概率
    win_probability = Column(String(20), nullable=True)
    
    # 创建时间，自动设置为当前时间
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # 更新时间，每次更新记录时自动更新
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


# 案件证据模型类
# 用于存储案件相关的证据信息
class CaseEvidence(Base):
    # 指定数据库表名为case_evidences
    __tablename__ = "case_evidences"

    # 证据ID，主键，自增
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 案件ID，外键关联到cases表
    # 每个证据必须属于某个案件
    case_id = Column(Integer, ForeignKey("cases.id"), nullable=False)
    
    # 证据名称，不能为空
    # 证据的简要名称
    evidence_name = Column(String(200), nullable=False)
    
    # 证据类型，不能为空
    # 如：合同、照片、录音、聊天记录等
    evidence_type = Column(String(50), nullable=False)
    
    # 证据描述，可以为空
    # 证据的详细说明
    description = Column(Text, nullable=True)
    
    # 文件路径，可以为空
    # 如果证据是文件，记录文件存储路径
    file_path = Column(String(500), nullable=True)
    
    # 是否为关键证据，默认为0（非关键）
    # 1表示关键证据，对案件有重要影响
    is_key_evidence = Column(Integer, default=0)
    
    # 创建时间，自动设置为当前时间
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# 案件进度模型类
# 用于记录案件的处理进展
class CaseProgress(Base):
    # 指定数据库表名为case_progress
    __tablename__ = "case_progress"

    # 进度ID，主键，自增
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 案件ID，外键关联到cases表
    # 每条进度记录必须属于某个案件
    case_id = Column(Integer, ForeignKey("cases.id"), nullable=False)
    
    # 阶段，不能为空
    # 案件处理所处的阶段，如：立案、调查、庭审等
    stage = Column(String(100), nullable=False)
    
    # 描述，可以为空
    # 该阶段的详细说明
    description = Column(Text, nullable=True)
    
    # 日期，可以为空
    # 该阶段发生或预计发生的日期
    date = Column(DateTime(timezone=True), nullable=True)
    
    # 备注，可以为空
    # 关于该阶段的补充说明
    notes = Column(Text, nullable=True)
    
    # 创建时间，自动设置为当前时间
    created_at = Column(DateTime(timezone=True), server_default=func.now())
