from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependency import get_db
from app.schemas import Ad, AdCreate, AdUpdate
from app.service import ads as  ads_service

router = APIRouter()

#Получить все объявления
@router.get('/ads')
def get_ads(db: Session = Depends(get_db)) -> list[Ad]:
    return ads_service.get_all_ads(db)

#Получить по айди объявление
@router.get('/ads/{ad_id}')
def get_ad_by_id(ad_id: int, db: Session = Depends(get_db)) -> Ad:
    return ads_service.get_ad_by_id(db, ad_id)


#Cоздать объявление
@router.post('/ads', status_code=201)
def create_ad(ad: AdCreate, db: Session = Depends(get_db)) -> Ad:
    return ads_service.create_ad(db, ad)


#Изменить объявление
@router.patch('/ads/{ad_id}')
def update_ad(ad_id: int, ad: AdUpdate, db: Session = Depends(get_db)) ->Ad:
    return ads_service.update_ad(db, ad_id, ad)


#Удалить объявление
@router.delete('/ads/{ad_id}', status_code=204)
def delete_ad(ad_id: int, db: Session = Depends(get_db)) -> None:
    return ads_service.delete_ad(db, ad_id)

    