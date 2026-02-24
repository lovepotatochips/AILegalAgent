# 导入Pydantic的BaseModel和Field，用于数据验证和类型定义
from pydantic import BaseModel, Field
# 导入Optional、List、Dict、Any等类型提示
from typing import Optional, List, Dict, Any
# 导入datetime类型，用于时间字段
from datetime import datetime


# 文书创建请求模型
# 用于接收用户创建文书的请求
class DocumentRequest(BaseModel):
    # 模板ID，可选
    # 如果基于模板生成，指定使用的模板ID
    template_id: Optional[int] = None
    
    # 文书类型，必填
    # 如：借款合同、劳动合同等
    document_type: str
    
    # 文书标题，必填
    # 用户自定义的文书名称
    title: str
    
    # 文书字段，可选，默认为空字典
    # 用于填充模板的键值对数据
    # default_factory=dict：使用dict()函数作为默认值工厂
    fields: Dict[str, Any] = Field(default_factory=dict)
    
    # 自定义内容，可选
    # 如果不使用模板，用户可以输入自定义内容
    custom_content: Optional[str] = None


# 文书优化请求模型
# 用于接收文书优化请求
class DocumentOptimizeRequest(BaseModel):
    # 文书ID，必填
    # 指定要优化的文书
    document_id: int
    
    # 原始内容，必填
    # 文书的原始文本内容
    original_content: str


# 文书响应模型
# 用于返回文书的详细信息
class DocumentResponse(BaseModel):
    # 文书ID
    id: int
    
    # 用户ID
    user_id: int
    
    # 模板ID
    template_id: Optional[int]
    
    # 文书类型
    document_type: str
    
    # 文书标题
    title: str
    
    # 文书内容
    content: str
    
    # 文书状态
    # draft：草稿，generated：已生成，optimized：已优化，completed：已完成
    status: str
    
    # 原始内容
    original_content: Optional[str]
    
    # 优化建议
    optimization_suggestions: Optional[str]
    
    # 文件路径
    # 如果文书导出为文件，记录文件路径
    file_path: Optional[str]
    
    # 标签
    tags: Optional[str]
    
    # 创建时间
    created_at: datetime
    
    # 更新时间
    updated_at: Optional[datetime]

    # Pydantic配置类
    class Config:
        # from_attributes=True：允许从ORM对象创建Pydantic模型
        from_attributes = True


# 文书模板响应模型
# 用于返回文书模板的信息
class DocumentTemplateResponse(BaseModel):
    # 模板ID
    id: int
    
    # 模板名称
    name: str
    
    # 模板分类
    category: str
    
    # 模板子分类
    subcategory: Optional[str]
    
    # 模板描述
    description: Optional[str]
    
    # 模板内容
    template_content: str
    
    # 模板字段定义
    # JSON格式的字段定义
    fields: Optional[str]
    
    # 使用次数
    usage_count: int
    
    # 创建时间
    created_at: datetime
    
    # 更新时间
    updated_at: Optional[datetime]

    # Pydantic配置类
    class Config:
        # from_attributes=True：允许从ORM对象创建Pydantic模型
        from_attributes = True
