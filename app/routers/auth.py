from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.security import create_access_token, verify_password
from app.schemas import Token

router = APIRouter(tags=["Authentication"])

@router.post("/api/token", response_model=Token)
async def login_for_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db)
):
    # Utilisateurs hardcodés (à remplacer par une vraie DB en production)
    HARDCODED_USERS = {
        "admin@test.com": {
            "password": "$2b$12$uE5S6zfJwFYpKeyl94uOuej/14or3IuHzmofnoiSJh4OVXnPZEKoO",  # "adminpass"
            "role": "admin",
            "user_id": 1,
            "is_active": True
        },
        "shareholder@test.com": {
            "password": "$2b$12$G3eB7KU7W7R7U5Vz5eTpBez7s5uY5WZ1Yb9XJd8Ld3eXfV5nY9H6S",  # "shareholderpass"
            "role": "shareholder",
            "user_id": 2,
            "is_active": True
        }
    }
    
    user_data = HARDCODED_USERS.get(form_data.username)
    
    # Vérifications
    if not user_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if not user_data.get("is_active", True):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive user"
        )
    
    if not verify_password(form_data.password, user_data["password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Génération du token
    access_token = create_access_token(
        data={
            "sub": form_data.username,
            "role": user_data["role"],
            "user_id": user_data["user_id"]
        }
    )
    
    return {"access_token": access_token, "token_type": "bearer"}