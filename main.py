from fastapi import FastAPI

from app.api.v1.ads import router as ads_router
from app.database import Base, engine

app = FastAPI(
    title='Marketplace API'
)

app.include_router(ads_router, prefix='/api/v1', tags=["ads"])

Base.metadata.create_all(bind=engine)

