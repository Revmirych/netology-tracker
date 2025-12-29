from typing import List
from sqlalchemy.orm import Session
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from io import BytesIO
import base64
from app.models import Task
from app.database import Base

def get_tasks_dataframe(db: Session, user_id: int):
    """
    Получает все задачи пользователя и возвращает в формате DataFrame
    
    Args:
        db (Session): Сессия базы данных
        user_id (int): ID пользователя
        
    Returns:
        pd.DataFrame: DataFrame с задачами пользователя
    """
    tasks = db.query(Task).filter(Task.user_id == user_id).all()
    
    data = []
    for task in tasks:
        data.append({
            'id': task.id,
            'title': task.title,
            'description': task.description,
            'status': task.status,
            'priority': task.priority,
            'due_date': task.due_date,
            'created_at': task.created_at,
            'updated_at': task.updated_at,
            'is_completed': task.is_completed,
            'category_id': task.category_id
        })
    
    return pd.DataFrame(data)

def get_status_statistics(db: Session, user_id: int):
    """
    Возвращает статистику по статусам задач
    
    Args:
        db (Session): Сессия базы данных
        user_id (int): ID пользователя
        
    Returns:
        dict: Словарь с статистикой по статусам
    """
    df = get_tasks_dataframe(db, user_id)
    if df.empty:
        return {}
    
    status_counts = df['status'].value_counts().to_dict()
    completion_rate = df['is_completed'].mean() * 100 if 'is_completed' in df.columns else 0
    
    return {
        'status_counts': status_counts,
        'completion_rate': completion_rate,
        'total_tasks': len(df)
    }

def get_priority_statistics(db: Session, user_id: int):
    """
    Возвращает статистику по приоритетам задач
    
    Args:
        db (Session): Сессия базы данных
        user_id (int): ID пользователя
        
    Returns:
        dict: Словарь с статистикой по приоритетам
    """
    df = get_tasks_dataframe(db, user_id)
    if df.empty:
        return {}
    
    priority_counts = df['priority'].value_counts().to_dict()
    return {
        'priority_counts': priority_counts,
        'total_tasks': len(df)
    }

def get_category_statistics(db: Session, user_id: int):
    """
    Возвращает статистику по категориям задач
    
    Args:
        db (Session): Сессия базы данных
        user_id (int): ID пользователя
        
    Returns:
        dict: Словарь с статистикой по категориям
    """
    df = get_tasks_dataframe(db, user_id)
    if df.empty:
        return {}
    
    category_counts = df['category_id'].value_counts().to_dict()
    return {
        'category_counts': category_counts,
        'total_tasks': len(df)
    }

def create_status_pie_chart(db: Session, user_id: int):
    """
    Создает круговую диаграмму по статусам задач
    
    Args:
        db (Session): Сессия базы данных
        user_id (int): ID пользователя
        
    Returns:
        str: base64-кодированное изображение диаграммы или None
    """
    df = get_tasks_dataframe(db, user_id)
    if df.empty:
        return None
    
    plt.figure(figsize=(8, 6))
    status_counts = df['status'].value_counts()
    
    if status_counts.empty:
        return None
    
    plt.pie(status_counts.values, labels=status_counts.index, autopct='%1.1f%%', startangle=90)
    plt.title('Распределение задач по статусам')
    
    buffer = BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    plot_data = base64.b64encode(buffer.getvalue()).decode('utf-8')
    plt.close()
    
    return plot_data

def create_priority_bar_chart(db: Session, user_id: int):
    """
    Создает столбчатую диаграмму по приоритетам задач
    
    Args:
        db (Session): Сессия базы данных
        user_id (int): ID пользователя
        
    Returns:
        str: base64-кодированное изображение диаграммы или None
    """
    df = get_tasks_dataframe(db, user_id)
    if df.empty:
        return None
    
    plt.figure(figsize=(10, 6))
    priority_counts = df['priority'].value_counts().sort_index()
    
    if priority_counts.empty:
        return None
    
    plt.bar(priority_counts.index.astype(str), priority_counts.values)
    plt.title('Распределение задач по приоритетам')
    plt.xlabel('Приоритет')
    plt.ylabel('Количество задач')
    
    buffer = BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    plot_data = base64.b64encode(buffer.getvalue()).decode('utf-8')
    plt.close()
    
    return plot_data

def create_completion_trend_chart(db: Session, user_id: int):
    """
    Создает график тренда выполнения задач
    
    Args:
        db (Session): Сессия базы данных
        user_id (int): ID пользователя
        
    Returns:
        str: base64-кодированное изображение диаграммы или None
    """
    df = get_tasks_dataframe(db, user_id)
    if df.empty:
        return None
    
    # Преобразуем даты в формат datetime
    df['created_at'] = pd.to_datetime(df['created_at'])
    df['date'] = df['created_at'].dt.date
    
    # Группируем по дате и считаем выполненные и общие задачи
    daily_stats = df.groupby('date').agg({
        'is_completed': ['count', 'sum']
    }).round(0)
    
    # Переименовываем столбцы
    daily_stats.columns = ['total', 'completed']
    daily_stats = daily_stats.reset_index()
    
    if daily_stats.empty:
        return None
    
    plt.figure(figsize=(12, 6))
    plt.plot(daily_stats['date'], daily_stats['total'], label='Всего задач', marker='o')
    plt.plot(daily_stats['date'], daily_stats['completed'], label='Выполнено задач', marker='o')
    
    plt.title('Тренд выполнения задач')
    plt.xlabel('Дата')
    plt.ylabel('Количество задач')
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    buffer = BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    plot_data = base64.b64encode(buffer.getvalue()).decode('utf-8')
    plt.close()
    
    return plot_data