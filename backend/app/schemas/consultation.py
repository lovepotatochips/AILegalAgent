# 导入Pydantic的BaseModel和Field，用于数据验证和类型定义
from pydantic import BaseModel, Field
# 导入Optional和List类型提示
from typing import Optional, List


# 咨询请求模型
# 用于接收用户提交的法律咨询请求
class ConsultationRequest(BaseModel):
    # 咨询问题，必填
    # 用户提出的法律问题
    question: str = Field(..., description="咨询问题")
    
    # 咨询类别，可选
    # 如：劳动纠纷、婚姻家庭、民间借贷等
    category: Optional[str] = Field(None, description="咨询类别")
    
    # 上下文信息，可选
    # 用户提供的相关背景信息，帮助AI更准确地回答
    context: Optional[str] = Field(None, description="上下文信息")
    
    // 是否深度咨询，默认为False
    // True表示需要更深入的分析和建议
    is_deep: bool = Field(False, description="是否深度咨询")


// 咨询响应模型
// 用于返回法律咨询的详细结果
class ConsultationResponse(BaseModel):
    // 咨询ID
    id: int
    
    // 咨询问题
    // 用户提出的问题
    question: str
    
    // 咨询答案
    // AI给出的专业法律解答
    answer: str
    
    // 法律依据
    // 回答所依据的相关法律条文
    legal_basis: Optional[str]
    
    // 解决方案
    // 针对问题的具体解决建议
    solution: Optional[str]
    
    // 风险提示
    // 需要注意的法律风险和注意事项
    risk_warning: Optional[str]
    
    # 所需材料
    # 解决问题需要准备的证明材料清单
    materials_needed: Optional[List[str]]
    
    # 操作步骤
    # 解决问题的具体操作流程
    steps: Optional[List[str]]
    
    # 是否已生成
    # True表示AI已生成完整回复
    is_generated: bool
    
    # 创建时间
    # 字符串格式的日期时间
    created_at: str

    # Pydantic配置类
    class Config:
        # from_attributes=True：允许从ORM对象创建Pydantic模型
        from_attributes = True
