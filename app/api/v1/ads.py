from fastapi import APIRouter

from app.schemas import Ad, AdCreate, AdUpdate
from app.service import ads as  ads_service

router = APIRouter()

#Получить все объявления
@router.get('/ads')
def get_ads() -> list[Ad]:
    return ads_service.get_all_ads()

#Получить по айди объявление
@router.get('/ads/{ad_id}')
def get_ad_by_id(ad_id: int) -> Ad:
    return ads_service.get_ad_by_id(ad_id)


#Cоздать объявление
@router.post('/ads', status_code=201)
def create_ad(ad: AdCreate) -> Ad:
    return ads_service.create_ad(ad)


#Изменить объявление
@router.patch('/ads/{ad_id}')
def update_ad(ad_id: int, ad: AdUpdate) ->Ad:
    return ads_service.update_ad(ad_id, ad)


#Удалить объявление
@router.delete('/ads/{ad_id}', status_code=204)
def delete_ad(ad_id: int) -> None:
    return ads_service.delete_ad(ad_id)

    