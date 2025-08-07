# tests/test_crud.py
import pytest
from app.crud import create_shareholder, create_share_issuance
from app.schemas import ShareholderCreate, ShareIssuanceCreate

@pytest.mark.asyncio
async def test_create_shareholder(db_session):
    data = ShareholderCreate(
        full_name="John Doe",
        contact_email="john@example.com"
    )
    shareholder = await create_shareholder(db_session, data)
    assert shareholder.id is not None
    assert shareholder.full_name == "John Doe"
    
