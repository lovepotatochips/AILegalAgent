from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from app.core.database import get_db
from app.core.deps import get_current_active_user
from app.models.user import User
from app.schemas.consultation import ConsultationRequest, ConsultationResponse

router = APIRouter()


@router.post("/consult", response_model=ConsultationResponse)
async def consult(
    request: ConsultationRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    from app.services.consultation_service import ConsultationService
    
    service = ConsultationService(db)
    return await service.consult(request, current_user.id)


@router.post("/deep-consult")
async def deep_consult(
    request: ConsultationRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    from app.services.consultation_service import ConsultationService
    
    service = ConsultationService(db)
    result = await service.deep_consult(request, current_user.id)
    
    return result
