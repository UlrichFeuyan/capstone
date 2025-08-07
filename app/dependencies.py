from fastapi import Depends, HTTPException, status, Request
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.security import get_current_user, require_admin, require_shareholder
from app.schemas import TokenData, SimpleLoginRequest

# Dépendance OAuth2 pour l'extraction du token
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/token")

async def get_current_active_user(
    token: str = Depends(oauth2_scheme)
) -> TokenData:
    """Obtient l'utilisateur courant actif"""
    user = get_current_user(token)
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Inactive user"
        )
    return user

async def get_db_session() -> AsyncSession:
    """Fournit une session de base de données asynchrone"""
    async with get_db() as session:
        yield session

async def get_admin_user(
    current_user: TokenData = Depends(get_current_active_user)
) -> TokenData:
    """Vérifie que l'utilisateur est un administrateur"""
    return require_admin(current_user)

async def get_shareholder_user(
    current_user: TokenData = Depends(get_current_active_user)
) -> TokenData:
    """Vérifie que l'utilisateur est un actionnaire"""
    return require_shareholder(current_user)

async def get_current_shareholder_profile(
    db: AsyncSession = Depends(get_db_session),
    current_user: TokenData = Depends(get_shareholder_user)
):
    """Obtient le profil actionnaire de l'utilisateur courant"""
    from app.crud import get_shareholder_by_user_id  # Import local pour éviter les dépendances circulaires
    profile = await get_shareholder_by_user_id(db, current_user.user_id)
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shareholder profile not found"
        )
    return profile

from fastapi import Depends, Request
from app.schemas import SimpleLoginRequest
import logging

logger = logging.getLogger(__name__)

async def get_simple_login_data(request: Request) -> SimpleLoginRequest:
    """Dépendance qui transforme le corps de la requête en modèle simplifié"""
    try:
        form_data = await request.form()
        logger.debug(f"Form data received: {dict(form_data)}")
        
        return SimpleLoginRequest(
            email=form_data.get("email"),
            password=form_data.get("password")
        )
    except Exception as e:
        logger.error(f"Error parsing form data: {str(e)}")
        raise
