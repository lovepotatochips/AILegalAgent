from sqlalchemy.orm import Session
from app.schemas.tools import CalculatorRequest, CalculatorResponse, CalendarEvent
from app.models.favorite import Favorite
from datetime import datetime, timedelta


class ToolsService:
    def __init__(self, db: Session):
        self.db = db

    def calculate_interest(self, request: CalculatorRequest) -> CalculatorResponse:
        if request.principal is None or request.rate is None or request.days is None:
            return CalculatorResponse(
                result=0,
                breakdown={},
                legal_basis="《民法典》第六百八十条",
                notes="请提供本金、利率和天数"
            )
        
        principal = request.principal
        rate = request.rate / 100
        days = request.days
        
        interest = principal * rate * days / 365
        
        return CalculatorResponse(
            result=round(interest, 2),
            breakdown={
                "本金": principal,
                "年利率": f"{request.rate}%",
                "天数": days,
                "利息计算": f"{principal} × {rate} × {days} / 365 = {interest:.2f}元"
            },
            legal_basis="《民法典》第六百八十条",
            notes="利息计算仅供参考，实际利率以合同约定为准"
        )

    def calculate_labor_compensation(self, request: CalculatorRequest) -> CalculatorResponse:
        if request.salary is None or request.work_years is None:
            return CalculatorResponse(
                result=0,
                breakdown={},
                legal_basis="《劳动合同法》第四十七条",
                notes="请提供工资和工作年限"
            )
        
        salary = request.salary
        work_years = request.work_years
        
        if work_years < 0.5:
            compensation = 0.5 * salary
        elif work_years % 1 >= 0.5:
            compensation = int(work_years) * salary + 1 * salary
        else:
            compensation = int(work_years) * salary
        
        return CalculatorResponse(
            result=round(compensation, 2),
            breakdown={
                "月工资": salary,
                "工作年限": work_years,
                "经济补偿计算": f"经济补偿金 = 月工资 × 工作年限 = {salary} × {work_years} = {compensation:.2f}元",
                "计算规则": "工作年限满1年支付1个月工资；不满半年按0.5年计算；满半年不满1年按1年计算"
            },
            legal_basis="《劳动合同法》第四十七条",
            notes="经济补偿计算标准为劳动者在劳动合同解除或终止前12个月的平均工资"
        )

    def calculate_accident_compensation(self, request: CalculatorRequest) -> CalculatorResponse:
        total = 0
        breakdown = {}
        
        if request.medical_expenses:
            total += request.medical_expenses
            breakdown["医疗费"] = request.medical_expenses
        
        if request.lost_wages:
            total += request.lost_wages
            breakdown["误工费"] = request.lost_wages
        
        if request.disability_level:
            disability_compensation = self._get_disability_compensation(request.disability_level)
            total += disability_compensation
            breakdown[f"残疾赔偿金（{request.disability_level}级）"] = disability_compensation
        
        return CalculatorResponse(
            result=round(total, 2),
            breakdown=breakdown,
            legal_basis="《民法典》第一千一百七十九条、第一千一百八十三条",
            notes="赔偿项目包括：医疗费、误工费、护理费、交通费、残疾赔偿金等，具体以法院判决为准"
        )

    def _get_disability_compensation(self, level: int) -> float:
        compensation_table = {
            1: 300000,
            2: 270000,
            3: 240000,
            4: 210000,
            5: 180000,
            6: 150000,
            7: 120000,
            8: 90000,
            9: 60000,
            10: 30000
        }
        return compensation_table.get(level, 0)

    def get_calendar_events(self, user_id: int) -> list:
        events = self.db.query(Favorite).filter(
            Favorite.user_id == user_id,
            Favorite.item_type == "calendar_event"
        ).all()
        
        return [{
            "id": e.id,
            "title": e.item_name,
            "event_type": e.category,
            "created_at": e.created_at
        } for e in events]

    def add_calendar_event(self, event: CalendarEvent, user_id: int) -> dict:
        favorite = Favorite(
            user_id=user_id,
            item_type="calendar_event",
            item_id=0,
            item_name=event.title,
            category=event.event_type
        )
        
        self.db.add(favorite)
        self.db.commit()
        self.db.refresh(favorite)
        
        return {
            "id": favorite.id,
            "title": event.title,
            "event_type": event.event_type,
            "event_date": event.event_date,
            "message": "事件已添加"
        }

    def get_favorites(self, user_id: int, item_type: str = None) -> list:
        query = self.db.query(Favorite).filter(Favorite.user_id == user_id)
        
        if item_type:
            query = query.filter(Favorite.item_type == item_type)
        
        favorites = query.order_by(Favorite.created_at.desc()).all()
        
        return [{
            "id": f.id,
            "item_type": f.item_type,
            "item_id": f.item_id,
            "item_name": f.item_name,
            "category": f.category,
            "created_at": f.created_at
        } for f in favorites]

    def add_favorite(self, user_id: int, item_type: str, item_id: int, item_name: str, category: str = None) -> dict:
        existing = self.db.query(Favorite).filter(
            Favorite.user_id == user_id,
            Favorite.item_type == item_type,
            Favorite.item_id == item_id
        ).first()
        
        if existing:
            return {"message": "已收藏", "id": existing.id}
        
        favorite = Favorite(
            user_id=user_id,
            item_type=item_type,
            item_id=item_id,
            item_name=item_name,
            category=category
        )
        
        self.db.add(favorite)
        self.db.commit()
        self.db.refresh(favorite)
        
        return {"message": "收藏成功", "id": favorite.id}

    def delete_favorite(self, favorite_id: int, user_id: int) -> dict:
        favorite = self.db.query(Favorite).filter(
            Favorite.id == favorite_id,
            Favorite.user_id == user_id
        ).first()
        
        if not favorite:
            from fastapi import HTTPException
            raise HTTPException(status_code=404, detail="收藏不存在")
        
        self.db.delete(favorite)
        self.db.commit()
        
        return {"message": "删除成功"}
