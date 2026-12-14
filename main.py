from fastapi import FastAPI

from app.api.v1.ads import router as ads_router
from app.api.v1.auth import router as auth_router
from app.api.v1.users  import router as user_router

from app.database import Base, engine

app = FastAPI(
    title='Marketplace API'
)

app.include_router(ads_router, prefix='/api/v1', tags=["ads"])
app.include_router(auth_router, prefix='/api/v1', tags=["auth"])
app.include_router(user_router, prefix='/api/v1', tags=['users'])

Base.metadata.create_all(bind=engine)

