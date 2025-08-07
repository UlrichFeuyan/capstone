from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.dependencies import require_admin
from app.schemas import ShareholderCreate, Shareholder
from app.crud import create_shareholder, get_shareholders_with_totals
from app.security import get_current_user
from sqlalchemy.orm import selectinload
from app.models import ShareholderProfile, User

router = APIRouter()

@router.post("/api/shareholders", response_model=Shareholder, dependencies=[Depends(require_admin)])
async def create_new_shareholder(
    shareholder: ShareholderCreate,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return await create_shareholder(db, shareholder)

@router.get("/api/shareholders", response_model=list[Shareholder])
async def list_shareholders(
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    # Chargez explicitement les relations nécessaires
    result = await db.execute(
        select(ShareholderProfile)
        .options(
            selectinload(ShareholderProfile.user),
            selectinload(ShareholderProfile.share_issuances)  # Chargez les émissions
        )
    )
    
    shareholders = result.scalars().all()
    
    return [
        {
            "id": sh.id,
            "full_name": sh.full_name,
            "contact_email": sh.contact_email,
            "user_id": sh.user.id,
            "total_shares": sum(i.number_of_shares for i in sh.share_issuances)
        }
        for sh in shareholders
    ]