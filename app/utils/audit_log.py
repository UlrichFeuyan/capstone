from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import AuditEvent
from app.schemas import AuditEventCreate


async def log_audit_event(
    db: AsyncSession,
    user_id: int,
    event_type: str,
    details: dict
):
    new_event = AuditEvent(
        user_id=user_id,
        event_type=event_type,
        event_time=datetime.utcnow(),
        details=details
    )
    db.add(new_event)
    await db.commit()
