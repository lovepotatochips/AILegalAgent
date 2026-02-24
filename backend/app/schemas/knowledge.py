# 导入Pydantic的BaseModel，用于数据验证和类型定义
from pydantic import BaseModel
# 导入Optional类型提示，用于可选字段
from typing import Optional
# 导入datetime类型，用于时间字段
from datetime import datetime


# 法律条文响应模型
# 用于返回法律条文的详细信息
class LawArticleResponse(BaseModel):
    # 条文ID
    id: int
    
    # 法律名称
    # 如：民法典、劳动合同法等
    law_name: str
    
    # 法律类型
    # civil：民法，criminal：刑法，administrative：行政法，labor：劳动法，commercial：商法，other：其他
    law_type: str
    
    # 条文编号
    # 如：第一条、第一百零一条等
    article_number: str
    
    # 条文标题
    # 条文的简短描述
    title: Optional[str]
    
    # 条文内容
    # 法律条文的具体文字内容
    content: str
    
    # 条文释义
    # 对条文的官方或专业解释
    interpretation: Optional[str]
    
    # 适用场景
    # 说明该条文适用的具体场景
    applicable_scenarios: Optional[str]
    
    # 标签
    # 用于分类和检索的关键词
    tags: Optional[str]
    
    # 是否已更新
    # 0表示未更新，1表示有最新版本
    is_updated: int
    
    # 版本号
    # 法律的版本标识
    version: Optional[str]
    
    # 生效日期
    # 法律条文开始生效的日期
    effective_date: Optional[datetime]
    
    # 创建时间
    created_at: datetime
    
    # 更新时间
    updated_at: Optional[datetime]

    # Pydantic配置类
    class Config:
        # from_attributes=True：允许从ORM对象创建Pydantic模型
        from_attributes = True


# 法律案例响应模型
# 用于返回法律案例的详细信息
class LegalCaseResponse(BaseModel):
    # 案例ID
    id: int
    
    # 案例名称
    # 案件的简要名称
    case_name: str
    
    # 案例类型
    # 如：劳动纠纷、合同纠纷等
    case_type: str
    
    # 法院名称
    # 审理该案件的法院
    court_name: Optional[str]
    
    # 地区
    # 案件发生的地区
    region: Optional[str]
    
    # 案例摘要
    # 案件的基本情况和经过
    case_summary: str
    
    # 关键要点
    # 案件的争议焦点和关键法律问题
    key_points: Optional[str]
    
    # 适用法律
    # 案件引用的相关法律条文
    applicable_laws: Optional[str]
    
    # 判决结果
    # 法院的最终判决结果
    judgment_result: Optional[str]
    
    # 判决日期
    # 法院做出判决的日期
    judgment_date: Optional[datetime]
    
    # 案号
    # 法院分配的案件编号
    case_number: Optional[str]
    
    # 来源URL
    # 案例原文的网页链接
    source_url: Optional[str]
    
    # 标签
    # 用于分类和检索的关键词
    tags: Optional[str]
    
    # 创建时间
    created_at: datetime

    # Pydantic配置类
    class Config:
        # from_attributes=True：允许从ORM对象创建Pydantic模型
        from_attributes = True


# 法律知识响应模型
# 用于返回法律知识条目的详细信息
class LegalKnowledgeResponse(BaseModel):
    # 知识ID
    id: int
    
    # 分类
    # 知识的类别，如：劳动法常识、婚姻法常识等
    category: str
    
    # 标题
    # 知识条目的标题
    title: str
    
    # 内容
    # 知识的详细内容
    content: str
    
    # 问题
    # 如果是问答形式的知识，存储问题内容
    question: Optional[str]
    
    # 答案
    # 如果是问答形式的知识，存储答案内容
    answer: Optional[str]
    
    # 标签
    # 用于分类和检索的关键词
    tags: Optional[str]
    
    # 浏览次数
    # 统计该知识条目的浏览次数
    view_count: int
    
    # 创建时间
    created_at: datetime
    
    # 更新时间
    updated_at: Optional[datetime]

    # Pydantic配置类
    class Config:
        # from_attributes=True：允许从ORM对象创建Pydantic模型
        from_attributes = True
