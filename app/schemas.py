from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr

# Schémas pour les utilisateurs
class UserBase(BaseModel):
    email: EmailStr
    role: str

class UserCreate(UserBase):
    password: str

class UserInDB(UserBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

# Schémas pour les actionnaires
class ShareholderBase(BaseModel):
    full_name: str
    contact_email: str
    identification_number: str | None = None

class ShareholderCreate(ShareholderBase):
    pass

class Shareholder(ShareholderBase):
    id: int
    user_id: int  # Champ requis
    total_shares: int | None = None  # Optionnel

    class Config:
        from_attributes = True  # Anciennement orm_mode = True
 
# Schémas pour les émissions d'actions
class ShareIssuanceBase(BaseModel):
    shareholder_id: int
    number_of_shares: int
    price_per_share: float

class ShareIssuanceCreate(ShareIssuanceBase):
    pass

class ShareIssuance(ShareIssuanceBase):
    id: int
    issue_date: datetime
    certificate_generated: bool

    class Config:
        from_attributes = True

# Schémas pour les événements d'audit
class AuditEventBase(BaseModel):
    event_type: str
    details: dict

class AuditEventCreate(AuditEventBase):
    user_id: int

class AuditEvent(AuditEventBase):
    id: int
    user_id: int
    event_time: datetime

    class Config:
        from_attributes = True

# Schémas pour l'authentification
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: str
    role: str
    user_id: int

    # Ajoutez cette méthode si vous voulez un accès dict-like
    def __getitem__(self, item):
        return getattr(self, item)

# Schéma pour la réponse des actionnaires avec totaux
class ShareholderWithTotal(BaseModel):
    id: int
    full_name: str
    contact_email: str
    total_shares: int


class TokenRequestForm(BaseModel):
    username: str  # Doit s'appeler 'username' pour Swagger
    password: str
    grant_type: str = "password"  # Champ requis par OAuth2
    scope: str = ""
    client_id: Optional[str] = None
    client_secret: Optional[str] = None

class SimpleLoginRequest(BaseModel):
    email: str
    password: str
