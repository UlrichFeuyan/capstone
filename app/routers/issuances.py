from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.dependencies import require_admin, require_shareholder
from app.schemas import ShareIssuanceCreate, ShareIssuance, TokenData
from app.crud import create_share_issuance, get_issuance_by_id, get_issuances_for_user, get_all_issuances
from app.security import get_current_user
from app.utils.audit_log import log_audit_event
from app.models import ShareIssuance as ShareIssuanceModel, ShareholderProfile

router = APIRouter()


@router.post("/api/issuances", response_model=ShareIssuance)
async def issue_new_shares(
    issuance: ShareIssuanceCreate,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(require_admin)
):
    # Validation avancée
    if issuance.number_of_shares <= 0:
        raise HTTPException(status_code=400, detail="Number of shares must be positive")
    
    try:
        db_issuance = await create_share_issuance(db, issuance)
        
        # Bonus: Audit trail
        await log_audit_event(
            db,
            user_id=current_user["user_id"],
            event_type="SHARE_ISSUANCE",
            details={
                "shareholder_id": issuance.shareholder_id,
                "shares_issued": issuance.number_of_shares
            }
        )
        
        # Bonus: Email notification (simulé)
        print(f"Email sent to shareholder: {db_issuance.shareholder.contact_email}")
        
        return db_issuance
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get("/api/issuances", response_model=list[ShareIssuance])
async def list_user_issuances(
    db: AsyncSession = Depends(get_db),
    current_user: TokenData = Depends(get_current_user)  # Type hint corrigé
):
    if current_user.role == "admin":  # Maintenant c'est un objet Pydantic
        # Logique admin
        result = await db.execute(select(ShareIssuanceModel))
    else:
        # Logique shareholder
        result = await db.execute(
            select(ShareIssuanceModel)
            .join(ShareholderProfile)
            .where(ShareholderProfile.user_id == current_user.user_id)
        )
    
    return result.scalars().all()