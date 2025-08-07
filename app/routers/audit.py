from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.dependencies import require_admin
from app.crud import get_audit_events
from app.security import get_current_user
from app.utils.audit_log import log_audit_event

router = APIRouter()


@router.get("/api/audit")
async def get_audit_logs(
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(require_admin)
):
    return await get_audit_events(db)
