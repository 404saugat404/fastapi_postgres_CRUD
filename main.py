from fastapi import FastAPI
from app.api.post_router.post_router import router as user_router
from app.core.database import Base, engine

app = FastAPI()

# Create tables on startup (development only)
@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(user_router, prefix="/users", tags=["Users"])
