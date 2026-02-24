# 导入Pydantic的BaseModel和Field，用于数据验证和类型定义
from pydantic import BaseModel, Field
# 导入Optional、Dict、Any等类型提示
from typing import Optional, Dict, Any
# 导入datetime类型，用于时间字段
from datetime import datetime


# 计算器请求模型
# 用于接收法律计算器的计算请求
class CalculatorRequest(BaseModel):
    # 本金，可选
    # 用于利息计算，如借款本金
    principal: Optional[float] = Field(None, description="本金")
    
    # 利率，可选
    # 用于利息计算，年利率或月利率
    rate: Optional[float] = Field(None, description="利率")
    
    # 天数，可选
    # 用于利息计算，借款天数
    days: Optional[int] = Field(None, description="天数")
    
    # 工资，可选
    # 用于劳动补偿计算，月工资
    salary: Optional[float] = Field(None, description="工资")
    
    # 工作年限，可选
    # 用于劳动补偿计算，工作年数
    work_years: Optional[float] = Field(None, description="工作年限")
    
    # 残疾等级，可选
    # 用于交通事故赔偿计算，1-10级
    disability_level: Optional[int] = Field(None, description="残疾等级")
    
    # 医疗费用，可选
    # 用于交通事故赔偿计算，医疗支出
    medical_expenses: Optional[float] = Field(None, description="医疗费用")
    
    # 误工费，可选
    # 用于交通事故赔偿计算，因误工减少的收入
    lost_wages: Optional[float] = Field(None, description="误工费")
    
    # 自定义参数，可选，默认为空字典
    # 用于其他自定义计算参数
    # default_factory=dict：使用dict()函数作为默认值工厂
    custom_params: Dict[str, Any] = Field(default_factory=dict)


# 计算器响应模型
# 用于返回法律计算器的计算结果
class CalculatorResponse(BaseModel):
    # 计算结果
    # 主要的计算结果数值
    result: float
    
    # 计算明细，可选
    # 详细展示各项计算内容的字典
    breakdown: Optional[Dict[str, Any]]
    
    # 法律依据，可选
    # 计算所依据的法律条文或规定
    legal_basis: Optional[str]
    
    # 备注说明，可选
    # 对计算结果的补充说明
    notes: Optional[str]


# 日历事件模型
# 用于创建法律日历的提醒事件
class CalendarEvent(BaseModel):
    # 事件标题，必填
    # 事件的简要描述
    title: str
    
    # 事件类型，必填
    # 如：诉讼时效、仲裁时效、开庭日期等
    event_type: str
    
    # 事件日期，必填
    # 事件发生的日期
    event_date: datetime
    
    # 提醒天数，可选，默认为7天
    # 提前多少天进行提醒
    reminder_days: Optional[int] = 7
    
    # 事件描述，可选
    # 事件的详细说明
    description: Optional[str]
