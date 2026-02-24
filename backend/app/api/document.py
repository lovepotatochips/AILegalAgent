from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_db
from app.core.deps import get_current_active_user
from app.models.user import User
from app.models.document import Document, DocumentTemplate
from app.schemas.document import DocumentRequest, DocumentResponse, DocumentOptimizeRequest, DocumentTemplateResponse

router = APIRouter()


@router.get("/templates", response_model=List[DocumentTemplateResponse])
async def get_document_templates(
    category: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    query = db.query(DocumentTemplate).filter(DocumentTemplate.is_active == 1)
    
    if category:
        query = query.filter(DocumentTemplate.category == category)
    
    templates = query.order_by(DocumentTemplate.usage_count.desc()).all()
    return templates


@router.get("/templates/{template_id}", response_model=DocumentTemplateResponse)
async def get_template_detail(
    template_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    template = db.query(DocumentTemplate).filter(DocumentTemplate.id == template_id).first()
    if not template:
        raise HTTPException(status_code=404, detail="模板不存在")
    return template


@router.post("/generate", response_model=DocumentResponse)
async def generate_document(
    request: DocumentRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    from app.services.document_service import DocumentService
    
    service = DocumentService(db)
    return await service.generate_document(request, current_user.id)


@router.post("/optimize")
async def optimize_document(
    request: DocumentOptimizeRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    from app.services.document_service import DocumentService
    
    service = DocumentService(db)
    return await service.optimize_document(request, current_user.id)


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    import aiofiles
    import os
    
    upload_dir = "./uploads"
    os.makedirs(upload_dir, exist_ok=True)
    
    file_path = os.path.join(upload_dir, f"{current_user.id}_{file.filename}")
    
    async with aiofiles.open(file_path, 'wb') as f:
        content = await file.read()
        await f.write(content)
    
    return {"file_path": file_path, "message": "文件上传成功"}


@router.get("/my-documents", response_model=List[DocumentResponse])
async def get_my_documents(
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    documents = db.query(Document).filter(
        Document.user_id == current_user.id
    ).order_by(Document.created_at.desc()).offset(skip).limit(limit).all()
    return documents


@router.get("/documents/{document_id}", response_model=DocumentResponse)
async def get_document_detail(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    document = db.query(Document).filter(
        Document.id == document_id,
        Document.user_id == current_user.id
    ).first()
    
    if not document:
        raise HTTPException(status_code=404, detail="文档不存在")
    
    return document


@router.delete("/documents/{document_id}")
async def delete_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    document = db.query(Document).filter(
        Document.id == document_id,
        Document.user_id == current_user.id
    ).first()
    
    if not document:
        raise HTTPException(status_code=404, detail="文档不存在")
    
    db.delete(document)
    db.commit()
    
    return {"message": "删除成功"}
