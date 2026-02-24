# 导入FastAPI的APIRouter、Depends、Query和HTTPException
from fastapi import APIRouter, Depends, Query, HTTPException
# 导入Session类型，用于数据库会话
from sqlalchemy.orm import Session
# 导入List和Optional类型，用于类型提示
from typing import List, Optional
# 导入数据库会话依赖函数
from app.core.database import get_db
# 导入获取当前激活用户的依赖函数
from app.core.deps import get_current_active_user
# 导入用户模型
from app.models.user import User
# 导入法律知识相关的数据模型
from app.models.law import LawArticle, LegalCase, LegalKnowledge
# 导入知识查询相关的响应模型
from app.schemas.knowledge import LawArticleResponse, LegalCaseResponse, LegalKnowledgeResponse

# 创建API路由器
# 用于组织知识查询相关的所有API端点
router = APIRouter()


# 搜索法律条文API端点
# GET请求到/api/knowledge/laws
# @param keyword: 搜索关键词，可选
# @param law_type: 法律类型，可选（如：民事、刑事、劳动等）
# @param skip: 跳过的记录数，用于分页，默认为0，最小值为0
# @param limit: 返回的记录数，用于分页，默认为20，最小值为1，最大值为100
# @param db: 数据库会话，通过依赖注入自动获取
# @param current_user: 当前登录用户，通过依赖注入自动获取
# @return: 返回法律条文列表
@router.get("/laws", response_model=List[LawArticleResponse])
async def search_laws(
    keyword: Optional[str] = Query(None),
    law_type: Optional[str] = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    # 创建基础查询
    query = db.query(LawArticle)
    
    # 如果提供了关键词，在标题和内容中搜索
    if keyword:
        query = query.filter(
            (LawArticle.title.contains(keyword)) |
            (LawArticle.content.contains(keyword))
        )
    
    # 如果提供了法律类型，按类型筛选
    if law_type:
        query = query.filter(LawArticle.law_type == law_type)
    
    # 按创建时间降序排列，支持分页
    laws = query.order_by(LawArticle.created_at.desc()).offset(skip).limit(limit).all()
    # 返回法律条文列表
    return laws


# 获取法条详情API端点
# GET请求到/api/knowledge/laws/{law_id}
# @param law_id: 法条ID，路径参数
# @param db: 数据库会话，通过依赖注入自动获取
# @param current_user: 当前登录用户，通过依赖注入自动获取
# @return: 返回法条详情
# @raise HTTPException: 如果法条不存在，抛出404错误
@router.get("/laws/{law_id}", response_model=LawArticleResponse)
async def get_law_detail(
    law_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    # 根据ID查询法条
    law = db.query(LawArticle).filter(LawArticle.id == law_id).first()
    # 如果法条不存在，抛出404异常
    if not law:
        raise HTTPException(status_code=404, detail="法条不存在")
    # 返回法条详情
    return law


# 搜索案例API端点
# GET请求到/api/knowledge/cases
# @param keyword: 搜索关键词，可选
# @param case_type: 案件类型，可选
# @param region: 地区，可选
# @param skip: 跳过的记录数，用于分页，默认为0，最小值为0
# @param limit: 返回的记录数，用于分页，默认为20，最小值为1，最大值为100
# @param db: 数据库会话，通过依赖注入自动获取
# @param current_user: 当前登录用户，通过依赖注入自动获取
# @return: 返回案例列表
@router.get("/cases", response_model=List[LegalCaseResponse])
async def search_cases(
    keyword: Optional[str] = Query(None),
    case_type: Optional[str] = Query(None),
    region: Optional[str] = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    # 创建基础查询
    query = db.query(LegalCase)
    
    # 如果提供了关键词，在案件名称和案情摘要中搜索
    if keyword:
        query = query.filter(
            (LegalCase.case_name.contains(keyword)) |
            (LegalCase.case_summary.contains(keyword))
        )
    
    # 如果提供了案件类型，按类型筛选
    if case_type:
        query = query.filter(LegalCase.case_type == case_type)
    
    # 如果提供了地区，按地区筛选
    if region:
        query = query.filter(LegalCase.region == region)
    
    # 按判决日期降序排列，支持分页
    cases = query.order_by(LegalCase.judgment_date.desc()).offset(skip).limit(limit).all()
    # 返回案例列表
    return cases


# 搜索知识API端点
# GET请求到/api/knowledge/knowledge
# @param keyword: 搜索关键词，可选
# @param category: 分类，可选
# @param skip: 跳过的记录数，用于分页，默认为0，最小值为0
# @param limit: 返回的记录数，用于分页，默认为20，最小值为1，最大值为100
# @param db: 数据库会话，通过依赖注入自动获取
# @param current_user: 当前登录用户，通过依赖注入自动获取
# @return: 返回知识列表
@router.get("/knowledge", response_model=List[LegalKnowledgeResponse])
async def search_knowledge(
    keyword: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    # 创建基础查询
    query = db.query(LegalKnowledge)
    
    # 如果提供了关键词，在标题和内容中搜索
    if keyword:
        query = query.filter(
            (LegalKnowledge.title.contains(keyword)) |
            (LegalKnowledge.content.contains(keyword))
        )
    
    # 如果提供了分类，按分类筛选
    if category:
        query = query.filter(LegalKnowledge.category == category)
    
    # 按查看次数降序排列，支持分页（热门的在前）
    knowledge = query.order_by(LegalKnowledge.view_count.desc()).offset(skip).limit(limit).all()
    # 返回知识列表
    return knowledge
