from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_db
from app.core.deps import get_current_active_user
from app.models.user import User
from app.models.compliance import ComplianceCheck, ComplianceReport
from app.schemas.compliance import ComplianceCheckRequest, ComplianceCheckResponse, ComplianceReportResponse

router = APIRouter()


@router.post("/check", response_model=ComplianceCheckResponse)
async def check_compliance(
    request: ComplianceCheckRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    from app.services.compliance_service import ComplianceService
    
    service = ComplianceService(db)
    return await service.check_compliance(request, current_user.id)


@router.post("/upload-check")
async def upload_check(
    file: UploadFile = File(...),
    check_type: str = "contract",
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    import aiofiles
    import os
    
    upload_dir = "./uploads/compliance"
    os.makedirs(upload_dir, exist_ok=True)
    
    file_path = os.path.join(upload_dir, f"{current_user.id}_{file.filename}")
    
    async with aiofiles.open(file_path, 'wb') as f:
        content = await file.read()
        await f.write(content)
    
    from app.services.compliance_service import ComplianceService
    service = ComplianceService(db)
    
    return await service.check_file_compliance(file_path, check_type, current_user.id)


@router.get("/checks", response_model=List[ComplianceCheckResponse])
async def get_compliance_checks(
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    checks = db.query(ComplianceCheck).filter(
        ComplianceCheck.user_id == current_user.id
    ).order_by(ComplianceCheck.created_at.desc()).offset(skip).limit(limit).all()
    return checks


@router.get("/checks/{check_id}/reports", response_model=List[ComplianceReportResponse])
async def get_compliance_reports(
    check_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    check = db.query(ComplianceCheck).filter(
        ComplianceCheck.id == check_id,
        ComplianceCheck.user_id == current_user.id
    ).first()
    
    if not check:
        raise HTTPException(status_code=404, detail="合规检查不存在")
    
    reports = db.query(ComplianceReport).filter(
        ComplianceReport.check_id == check_id
    ).all()
    
    return reports


@router.get("/checks/{check_id}", response_model=ComplianceCheckResponse)
async def get_compliance_check_detail(
    check_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    check = db.query(ComplianceCheck).filter(
        ComplianceCheck.id == check_id,
        ComplianceCheck.user_id == current_user.id
    ).first()
    
    if not check:
        raise HTTPException(status_code=404, detail="合规检查不存在")
    
    return check


@router.delete("/checks/{check_id}")
async def delete_compliance_check(
    check_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    check = db.query(ComplianceCheck).filter(
        ComplianceCheck.id == check_id,
        ComplianceCheck.user_id == current_user.id
    ).first()
    
    if not check:
        raise HTTPException(status_code=404, detail="合规检查不存在")
    
    db.query(ComplianceReport).filter(ComplianceReport.check_id == check_id).delete()
    db.delete(check)
    db.commit()
    
    return {"message": "删除成功"}
