# 导入Pydantic的BaseModel和Field，用于数据验证和类型定义
from pydantic import BaseModel, Field
# 导入Optional类型提示，用于可选字段
from typing import Optional
# 导入datetime类型，用于时间字段
from datetime import datetime


# 合规审核请求模型
# 用于接收用户提交的合规审核请求
class ComplianceCheckRequest(BaseModel):
    # 审核类型，必填
    # contract：合同审核，policy：制度审核，workplace：职场审核，behavior：行为审核
    check_type: str = Field(..., description="审核类型：contract/policy/workplace/behavior")
    
    # 目标类型，必填
    # 如：借款合同、员工手册等
    target_type: str = Field(..., description="目标类型")
    
    # 目标名称，可选
    # 被审核对象的名称
    target_name: Optional[str] = Field(None, description="目标名称")
    
    # 审核内容，必填
    # 被审核对象的完整文本内容
    content: str = Field(..., description="审核内容")


# 合规审核响应模型
# 用于返回合规审核的摘要信息
class ComplianceCheckResponse(BaseModel):
    # 审核ID
    id: int
    
    # 用户ID
    user_id: int
    
    # 审核类型
    check_type: str
    
    # 目标类型
    target_type: str
    
    # 目标名称
    target_name: Optional[str]
    
    # 风险总数
    risk_count: int
    
    # 高风险数量
    high_risk_count: int
    
    # 中风险数量
    medium_risk_count: int
    
    # 低风险数量
    low_risk_count: int
    
    # 创建时间
    created_at: datetime

    # Pydantic配置类
    class Config:
        # from_attributes=True：允许从ORM对象创建Pydantic模型
        from_attributes = True


# 合规报告响应模型
# 用于返回详细的合规审核结果
class ComplianceReportResponse(BaseModel):
    # 报告ID
    id: int
    
    # 审核ID
    check_id: int
    
    # 风险等级
    # high：高风险，medium：中风险，low：低风险
    risk_level: str
    
    # 风险描述
    risk_description: str
    
    # 风险位置
    risk_location: Optional[str]
    
    # 修改建议
    suggestion: Optional[str]
    
    # 适用法律
    applicable_law: Optional[str]
    
    # 创建时间
    created_at: datetime

    # Pydantic配置类
    class Config:
        # from_attributes=True：允许从ORM对象创建Pydantic模型
        from_attributes = True
