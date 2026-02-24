# 导入SQLAlchemy的列类型，包括外键和枚举
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum
# 导入SQLAlchemy的函数模块
from sqlalchemy.sql import func
# 导入ORM模型基类
from app.core.database import Base
# 导入Python标准枚举模块
import enum


# 合规审核类型枚举
# 定义可以进行合规审核的内容类型
class ComplianceType(enum.Enum):
    CONTRACT = "contract"     # 合同审核
    POLICY = "policy"        # 制度审核
    WORKPLACE = "workplace"  # 职场审核
    BEHAVIOR = "behavior"    # 行为审核


# 风险等级枚举
# 定义合规审核中发现的风险等级
class RiskLevel(enum.Enum):
    HIGH = "high"       # 高风险：需要立即处理
    MEDIUM = "medium"   # 中风险：建议处理
    LOW = "low"         # 低风险：可以参考


# 合规审核模型类
# 用于存储用户的合规审核请求和结果摘要
class ComplianceCheck(Base):
    # 指定数据库表名为compliance_checks
    __tablename__ = "compliance_checks"

    # 审核ID，主键，自增
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 用户ID，外键关联到users表
    # 每个审核请求必须属于某个用户
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # 审核类型，枚举类型，不能为空
    # 使用ComplianceType枚举：CONTRACT、POLICY、WORKPLACE、BEHAVIOR
    check_type = Column(Enum(ComplianceType), nullable=False)
    
    # 目标类型，不能为空
    # 被审核对象的类型，如：借款合同、员工手册等
    target_type = Column(String(50), nullable=False)
    
    # 目标名称，可以为空
    # 被审核对象的名称
    target_name = Column(String(200), nullable=True)
    
    # 审核内容，不能为空
    # 被审核对象的完整文本内容
    content = Column(Text, nullable=False)
    
    # 文件路径，可以为空
    # 如果上传的是文件，记录文件存储路径
    file_path = Column(String(500), nullable=True)
    
    # 风险总数，默认为0
    # 统计发现的风险项总数
    risk_count = Column(Integer, default=0)
    
    # 高风险数量，默认为0
    high_risk_count = Column(Integer, default=0)
    
    # 中风险数量，默认为0
    medium_risk_count = Column(Integer, default=0)
    
    # 低风险数量，默认为0
    low_risk_count = Column(Integer, default=0)
    
    # 创建时间，自动设置为当前时间
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# 合规报告模型类
# 用于存储具体的合规审核结果和风险详情
class ComplianceReport(Base):
    # 指定数据库表名为compliance_reports
    __tablename__ = "compliance_reports"

    # 报告ID，主键，自增
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    
    # 审核ID，外键关联到compliance_checks表
    # 每个报告属于某个审核请求
    check_id = Column(Integer, ForeignKey("compliance_checks.id"), nullable=False)
    
    # 风险等级，枚举类型，不能为空
    # 使用RiskLevel枚举：HIGH、MEDIUM、LOW
    risk_level = Column(Enum(RiskLevel), nullable=False)
    
    # 风险描述，不能为空
    # 详细说明风险的具体内容
    risk_description = Column(String(500), nullable=False)
    
    # 风险位置，可以为空
    # 风险在原文中的位置或章节
    risk_location = Column(String(200), nullable=True)
    
    # 修改建议，可以为空
    # 针对该风险的建议修改方案
    suggestion = Column(Text, nullable=True)
    
    # 适用法律，可以为空
    # 与该风险相关的法律条文
    applicable_law = Column(String(300), nullable=True)
    
    # 创建时间，自动设置为当前时间
    created_at = Column(DateTime(timezone=True), server_default=func.now())
