from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import Optional
from app.core.database import get_db
from app.core.deps import get_current_active_user
from app.models.user import User
from app.schemas.tools import CalculatorRequest, CalculatorResponse, CalendarEvent

router = APIRouter()


@router.post("/calculator/interest", response_model=CalculatorResponse)
async def calculate_interest(
    request: CalculatorRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    from app.services.tools_service import ToolsService
    
    service = ToolsService(db)
    return service.calculate_interest(request)


@router.post("/calculator/labor", response_model=CalculatorResponse)
async def calculate_labor_compensation(
    request: CalculatorRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    from app.services.tools_service import ToolsService
    
    service = ToolsService(db)
    return service.calculate_labor_compensation(request)


@router.post("/calculator/accident", response_model=CalculatorResponse)
async def calculate_accident_compensation(
    request: CalculatorRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    from app.services.tools_service import ToolsService
    
    service = ToolsService(db)
    return service.calculate_accident_compensation(request)


@router.get("/calendar/events")
async def get_calendar_events(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    from app.services.tools_service import ToolsService
    
    service = ToolsService(db)
    return service.get_calendar_events(current_user.id)


@router.post("/calendar/events")
async def add_calendar_event(
    event: CalendarEvent,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    from app.services.tools_service import ToolsService
    
    service = ToolsService(db)
    return service.add_calendar_event(event, current_user.id)


@router.get("/favorites")
async def get_favorites(
    item_type: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    from app.services.tools_service import ToolsService
    
    service = ToolsService(db)
    return service.get_favorites(current_user.id, item_type)


@router.post("/favorites")
async def add_favorite(
    item_type: str,
    item_id: int,
    item_name: str,
    category: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    from app.services.tools_service import ToolsService
    
    service = ToolsService(db)
    return service.add_favorite(current_user.id, item_type, item_id, item_name, category)


@router.delete("/favorites/{favorite_id}")
async def delete_favorite(
    favorite_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    from app.services.tools_service import ToolsService
    
    service = ToolsService(db)
    return service.delete_favorite(favorite_id, current_user.id)
