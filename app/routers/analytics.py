from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import database, auth, models
from app.analytics import (
    get_status_statistics, 
    get_priority_statistics, 
    get_category_statistics,
    create_status_pie_chart,
    create_priority_bar_chart,
    create_completion_trend_chart
)

router = APIRouter(
    prefix="/analytics",
    tags=["analytics"]
)

@router.get("/status-statistics")
def get_status_stats(
    db: Session = Depends(database.my_session_local),
    current_user: models.User = Depends(auth.get_current_user)
):
    """
    Получает статистику по статусам задач пользователя
    """
    return get_status_statistics(db, current_user.id)

@router.get("/priority-statistics")
def get_priority_stats(
    db: Session = Depends(database.my_session_local),
    current_user: models.User = Depends(auth.get_current_user)
):
    """
    Получает статистику по приоритетам задач пользователя
    """
    return get_priority_statistics(db, current_user.id)

@router.get("/category-statistics")
def get_category_stats(
    db: Session = Depends(database.my_session_local),
    current_user: models.User = Depends(auth.get_current_user)
):
    """
    Получает статистику по категориям задач пользователя
    """
    return get_category_statistics(db, current_user.id)

@router.get("/status-chart")
def get_status_chart(
    db: Session = Depends(database.my_session_local),
    current_user: models.User = Depends(auth.get_current_user)
):
    """
    Возвращает диаграмму статусов задач пользователя
    """
    return {"chart": create_status_pie_chart(db, current_user.id)}

@router.get("/priority-chart")
def get_priority_chart(
    db: Session = Depends(database.my_session_local),
    current_user: models.User = Depends(auth.get_current_user)
):
    """
    Возвращает диаграмму приоритетов задач пользователя
    """
    return {"chart": create_priority_bar_chart(db, current_user.id)}

@router.get("/completion-trend-chart")
def get_completion_trend_chart(
    db: Session = Depends(database.my_session_local),
    current_user: models.User = Depends(auth.get_current_user)
):
    """
    Возвращает график тренда выполнения задач пользователя
    """
    return {"chart": create_completion_trend_chart(db, current_user.id)}

@router.get("/full-report")
def get_full_report(
    db: Session = Depends(database.my_session_local),
    current_user: models.User = Depends(auth.get_current_user)
):
    """
    Возвращает полный отчет по аналитике задач пользователя
    """
    status_stats = get_status_statistics(db, current_user.id)
    priority_stats = get_priority_statistics(db, current_user.id)
    category_stats = get_category_statistics(db, current_user.id)
    
    return {
        "status_statistics": status_stats,
        "priority_statistics": priority_stats,
        "category_statistics": category_stats,
        "charts": {
            "status_pie_chart": create_status_pie_chart(db, current_user.id),
            "priority_bar_chart": create_priority_bar_chart(db, current_user.id),
            "completion_trend_chart": create_completion_trend_chart(db, current_user.id)
        }
    }