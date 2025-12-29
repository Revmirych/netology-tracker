from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app import models, schemas, database

SECRET_KEY = "0a7e47f7c7a1578e6e61e57e555089915a3a1e584e9e4b7e47f7c7a1578e6e61"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/users/login")

def verify_password(plain_password, hashed_password):
    """
    Проверяет, соответствует ли открытый пароль хэшированному
    
    Args:
        plain_password (str): Пароль в открытом виде
        hashed_password (str): Хэшированный пароль
        
    Returns:
        bool: True если пароли совпадают, иначе False
    """
    # Проверяем с усеченным паролем
    truncated_password = plain_password[:72] if len(plain_password) > 72 else plain_password
    return pwd_context.verify(truncated_password, hashed_password)

def get_password_hash(password):
    """
    Создает хэш пароля
    
    Args:
        password (str): Пароль в открытом виде
        
    Returns:
        str: Хэшированный пароль
    """
    # Ограничение длины пароля до 72 байт из-за ограничений bcrypt
    truncated_password = password[:72] if len(password) > 72 else password
    return pwd_context.hash(truncated_password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    Создает JWT токен
    
    Args:
        data (dict): Данные для включения в токен
        expires_delta (Optional[timedelta]): Время жизни токена
        
    Returns:
        str: JWT токен
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def get_user(db: Session, username: str):
    """
    Получает пользователя по имени
    
    Args:
        db (Session): Сессия базы данных
        username (str): Имя пользователя
        
    Returns:
        models.User: Объект пользователя или None
    """
    return db.query(models.User).filter(models.User.username == username).first()

def authenticate_user(db: Session, username: str, password: str):
    """
    Аутентифицирует пользователя по имени и паролю
    
    Args:
        db (Session): Сессия базы данных
        username (str): Имя пользователя
        password (str): Пароль
        
    Returns:
        models.User: Объект пользователя если аутентификация успешна, иначе False
    """
    user = get_user(db, username)
    if not user or not verify_password(password, user.password_hash):
        return False
    return user

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(database.my_session_local)):
    """
    Получает текущего пользователя по токену
    
    Args:
        token (str): JWT токен
        db (Session): Сессия базы данных
        
    Returns:
        models.User: Объект текущего пользователя
        
    Raises:
        HTTPException: Если токен недействителен
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    user = get_user(db, username=username)
    if user is None:
        raise credentials_exception
    return user
