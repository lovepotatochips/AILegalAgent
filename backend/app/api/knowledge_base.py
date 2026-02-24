from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import Dict
from app.core.database import get_db
from app.core.deps import get_current_active_user
from app.models.user import User
from app.services.knowledge_service import KnowledgeService
from app.services.web_scraping_service import WebScrapingService
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/index/laws")
async def index_laws(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    background_tasks: BackgroundTasks = BackgroundTasks()
):
    if current_user.user_type != "admin":
        raise HTTPException(status_code=403, detail="仅管理员可以索引知识库")
    
    def index_task():
        try:
            knowledge_service = KnowledgeService(db)
            count = knowledge_service.index_all_laws()
            logger.info(f"Indexed {count} laws")
        except Exception as e:
            logger.error(f"Index task failed: {e}")
    
    background_tasks.add_task(index_task)
    
    return {"message": "开始索引法律条款，后台任务已启动"}


@router.post("/index/cases")
async def index_cases(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    background_tasks: BackgroundTasks = BackgroundTasks()
):
    if current_user.user_type != "admin":
        raise HTTPException(status_code=403, detail="仅管理员可以索引知识库")
    
    def index_task():
        try:
            knowledge_service = KnowledgeService(db)
            count = knowledge_service.index_all_cases()
            logger.info(f"Indexed {count} cases")
        except Exception as e:
            logger.error(f"Index task failed: {e}")
    
    background_tasks.add_task(index_task)
    
    return {"message": "开始索引案例，后台任务已启动"}


@router.post("/index/knowledge")
async def index_knowledge(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    background_tasks: BackgroundTasks = BackgroundTasks()
):
    if current_user.user_type != "admin":
        raise HTTPException(status_code=403, detail="仅管理员可以索引知识库")
    
    def index_task():
        try:
            knowledge_service = KnowledgeService(db)
            count = knowledge_service.index_all_knowledge()
            logger.info(f"Indexed {count} knowledge items")
        except Exception as e:
            logger.error(f"Index task failed: {e}")
    
    background_tasks.add_task(index_task)
    
    return {"message": "开始索引知识库，后台任务已启动"}


@router.post("/index/all")
async def index_all(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    background_tasks: BackgroundTasks = BackgroundTasks()
):
    if current_user.user_type != "admin":
        raise HTTPException(status_code=403, detail="仅管理员可以索引知识库")
    
    def index_all_task():
        try:
            knowledge_service = KnowledgeService(db)
            law_count = knowledge_service.index_all_laws()
            case_count = knowledge_service.index_all_cases()
            knowledge_count = knowledge_service.index_all_knowledge()
            logger.info(f"Indexed {law_count} laws, {case_count} cases, {knowledge_count} knowledge items")
        except Exception as e:
            logger.error(f"Index all task failed: {e}")
    
    background_tasks.add_task(index_all_task)
    
    return {"message": "开始索引所有知识库数据，后台任务已启动"}


@router.post("/fetch-law")
async def fetch_law_from_web(
    law_name: str,
    source: str = "auto",
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
    background_tasks: BackgroundTasks = BackgroundTasks()
):
    if current_user.user_type != "admin":
        raise HTTPException(status_code=403, detail="仅管理员可以获取法律条款")
    
    def fetch_task():
        try:
            scraping_service = WebScrapingService(db)
            count = scraping_service.fetch_and_save_law(law_name, source)
            logger.info(f"Fetched and saved {count} articles for {law_name}")
        except Exception as e:
            logger.error(f"Fetch task failed: {e}")
    
    background_tasks.add_task(fetch_task)
    
    return {"message": f"开始获取法律条款: {law_name}"}


@router.post("/fetch-common-laws")
async def fetch_common_laws(
    background_tasks: BackgroundTasks = BackgroundTasks(),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    if current_user.user_type != "admin":
        raise HTTPException(status_code=403, detail="仅管理员可以获取法律条款")
    
    def fetch_task():
        try:
            scraping_service = WebScrapingService(db)
            results = scraping_service.fetch_common_laws()
            logger.info(f"Fetched common laws: {results}")
        except Exception as e:
            logger.error(f"Fetch common laws task failed: {e}")
    
    background_tasks.add_task(fetch_task)
    
    return {"message": "开始获取常用法律条款，后台任务已启动"}


@router.get("/search")
async def search_knowledge_base(
    query: str,
    n_results: int = 5,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    try:
        knowledge_service = KnowledgeService(db)
        results = knowledge_service.search_all(query, n_results)
        return results
    except Exception as e:
        logger.error(f"Search failed: {e}")
        raise HTTPException(status_code=500, detail="搜索失败")


@router.get("/stats")
async def get_knowledge_base_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    from app.models.law import LawArticle, LegalCase, LegalKnowledge
    
    law_count = db.query(LawArticle).count()
    case_count = db.query(LegalCase).count()
    knowledge_count = db.query(LegalKnowledge).count()
    
    from app.core.vector_db import vector_db
    
    law_indexed = vector_db.get_collection_count("legal_laws")
    case_indexed = vector_db.get_collection_count("legal_cases")
    knowledge_indexed = vector_db.get_collection_count("legal_knowledge")
    
    return {
        "database": {
            "laws": law_count,
            "cases": case_count,
            "knowledge": knowledge_count
        },
        "vector_index": {
            "laws": law_indexed,
            "cases": case_indexed,
            "knowledge": knowledge_indexed
        },
        "status": {
            "laws_indexed": law_count > 0 and law_indexed > 0,
            "cases_indexed": case_count > 0 and case_indexed > 0,
            "knowledge_indexed": knowledge_count > 0 and knowledge_indexed > 0
        }
    }
