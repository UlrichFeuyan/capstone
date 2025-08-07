from fastapi import FastAPI
from app.routers import auth, shareholders, issuances, audit
from app.database import engine, Base
import asyncio
import logging
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Cap Stone API",
    description="Backend for Cap Table Management",
    version="1.0.0"
)

# Configuration CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # À restreindre en production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configurez le logging au début de votre application
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler()
    ]
)

# Include routers
app.include_router(auth.router)
app.include_router(shareholders.router)
app.include_router(issuances.router)
app.include_router(audit.router)

@app.on_event("startup")
async def init_db():
    # Pas nécessaire si on utilise Alembic
    async with engine.begin() as conn:
        # Utilisez cette ligne pour créer les tables (démo seulement)
        # await conn.run_sync(Base.metadata.create_all)
        pass

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
