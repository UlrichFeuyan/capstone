from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import User, ShareholderProfile, ShareIssuance, AuditEvent
from app.schemas import ShareholderCreate, ShareIssuanceCreate, AuditEventCreate
from app.security import get_password_hash


async def get_user_by_email(db: AsyncSession, email: str):
    result = await db.execute(select(User).filter(User.email == email))
    return result.scalars().first()

async def create_shareholder(db: AsyncSession, shareholder: ShareholderCreate):
    # Créer d'abord le User
    user = User(
        email=shareholder.contact_email,
        hashed_password=get_password_hash("temporary_password"),
        role="shareholder"
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    
    # Créer le profil shareholder
    db_shareholder = ShareholderProfile(
        user_id=user.id,
        full_name=shareholder.full_name,
        contact_email=shareholder.contact_email,
        identification_number=shareholder.identification_number
    )
    db.add(db_shareholder)
    await db.commit()
    await db.refresh(db_shareholder)
    return db_shareholder

async def get_shareholders_with_totals(db: AsyncSession):
    result = await db.execute(
        select(ShareholderProfile)
        .options(selectinload(ShareholderProfile.share_issuances))
    )
    return result.scalars().all()

async def create_share_issuance(db: AsyncSession, issuance: ShareIssuanceCreate):
    # Récupérer le shareholder
    shareholder = await db.get(ShareholderProfile, issuance.shareholder_id)
    if not shareholder:
        raise ValueError("Shareholder not found")
    
    # Créer l'émission
    db_issuance = ShareIssuance(
        shareholder_id=issuance.shareholder_id,
        number_of_shares=issuance.number_of_shares,
        price_per_share=issuance.price_per_share
    )
    db.add(db_issuance)
    
    # Mettre à jour le total d'actions
    shareholder.total_shares = (shareholder.total_shares or 0) + issuance.number_of_shares
    
    await db.commit()
    await db.refresh(db_issuance)
    return db_issuance

async def get_issuance_by_id(db: AsyncSession, issuance_id: int):
    result = await db.execute(
        select(ShareIssuance)
        .filter(ShareIssuance.id == issuance_id)
        .options(selectinload(ShareIssuance.shareholder))
    )
    return result.scalars().first()

async def get_issuances_for_user(db: AsyncSession, user_id: int):
    # Implémentation manquante dans votre code
    result = await db.execute(
        select(ShareIssuance)
        .join(ShareholderProfile)
        .filter(ShareholderProfile.user_id == user_id)
    )
    return result.scalars().all()

async def get_all_issuances(db: AsyncSession):
    result = await db.execute(
        select(ShareIssuance)
        .options(selectinload(ShareIssuance.shareholder))
    )
    return result.scalars().all()

async def get_audit_events(db: AsyncSession):
    result = await db.execute(
        select(AuditEvent)
        .order_by(AuditEvent.event_time.desc())
    )
    return result.scalars().all()
