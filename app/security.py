from datetime import datetime, timedelta
from fastapi.security import OAuth2PasswordBearer
from passlib.context import CryptContext
from jose import jwt, JWTError
from fastapi.security import OAuth2PasswordBearer
from pydantic_settings import BaseSettings
from jose.constants import Algorithms
from fastapi import Depends, HTTPException, status
from app.config import settings
from app.schemas import TokenData

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/token")

SECRET_KEY = settings.SECRET_KEY
ALGORITHM = settings.ALGORITHM

# Configuration du contexte de hachage de mot de passe
pwd_context = CryptContext(
    schemes=["bcrypt", "argon2", "django_pbkdf2_sha256"],
    deprecated="auto",
    bcrypt__rounds=12,
    argon2__time_cost=2,
    argon2__memory_cost=1024,
    argon2__parallelism=2,
)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Vérifie le mot de passe avec tolérance aux formats"""
    try:
        return pwd_context.verify(plain_password, hashed_password)
    except Exception as e:
        # Log d'erreur détaillé
        print(f"Password verification failed: {str(e)}")
        return False

def get_password_hash(password: str) -> str:
    """Génère un hash bcrypt pour le mot de passe"""
    return pwd_context.hash(password)

def create_access_token(data: dict) -> str:
    """Crée un token JWT d'accès"""
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

def decode_token(token: str) -> TokenData:
    """Décode et valide un token JWT"""
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        email: str = payload.get("sub")
        role: str = payload.get("role")
        user_id: int = payload.get("user_id")
        
        if email is None or role is None or user_id is None:
            raise JWTError("Invalid token payload")
            
        return TokenData(email=email, role=role, user_id=user_id)
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

async def get_current_user(token: str = Depends(oauth2_scheme)) -> TokenData:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        # Convertir le payload en TokenData
        return TokenData(
            email=payload.get("sub"),
            role=payload.get("role"),
            user_id=payload.get("user_id")
        )
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

def require_admin(current_user: TokenData = Depends(get_current_user)) -> TokenData:
    """Vérifie que l'utilisateur a le rôle admin"""
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin privileges required"
        )
    return current_user

def require_shareholder(current_user: TokenData = Depends(get_current_user)) -> TokenData:
    """Vérifie que l'utilisateur a le rôle shareholder"""
    if current_user.role != "shareholder":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Shareholder account required"
        )
    return current_user